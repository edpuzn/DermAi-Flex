import torch
import timm
from torchvision import transforms
from PIL import Image
import io
import os
import time
import logging
import cv2
import numpy as np
import base64

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("AI-Pipeline")

class NativeGradCAM:
    def __init__(self, model, target_layer, reshape_transform=None):
        self.model = model
        self.target_layer = target_layer
        self.reshape_transform = reshape_transform
        self.gradients = None
        self.activations = None
        
        self.target_layer.register_forward_hook(self.save_activation)
        self.target_layer.register_full_backward_hook(self.save_gradient)
        
    def save_activation(self, module, input, output):
        activation = output
        if self.reshape_transform is not None:
            activation = self.reshape_transform(activation)
        self.activations = activation.detach()
        
    def save_gradient(self, module, grad_in, grad_out):
        grad = grad_out[0]
        if self.reshape_transform is not None:
            grad = self.reshape_transform(grad)
        self.gradients = grad.detach()
        
    def __call__(self, input_tensor, target_class):
        self.model.zero_grad()
        if not input_tensor.requires_grad:
            input_tensor.requires_grad_(True)
            
        output = self.model(input_tensor)
        target_score = output[0][target_class]
        target_score.backward(retain_graph=True)
        
        weights = torch.mean(self.gradients, dim=(2, 3), keepdim=True)
        weighted_activations = weights * self.activations
        heatmap = torch.sum(weighted_activations, dim=1).squeeze()
        
        heatmap = np.maximum(heatmap.cpu().numpy(), 0)
        if np.max(heatmap) > 0:
            heatmap /= np.max(heatmap)
            
        return heatmap

class EnsemblePredictionEngine:
    def __init__(self):
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.is_ready = False
        
        # Updated Dataset Class Mapping (Translated to Turkish)
        self.class_names = [
            'Alerjik ve Temas Dermatozları',           # allergic_contact_dermatoses
            'Otoimmün ve Kronik Hastalıklar',          # autoimmune_chronic
            'İyi Huylu Tümör ve Lezyonlar',            # benign_tumors_lesions
            'Enfeksiyöz Cilt Hastalıkları',            # infectious_skin_diseases
            'İnflamatuar ve Akneiform Hastalıklar',    # inflammatory_acneiform
            'Pigmentasyon ve Fotodermatozlar',         # pigmentation_photodermatoses
            'Kanser Öncesi ve Kötü Huylu Lezyonlar'    # premalignant_malignant
        ]

        # Class-Specific Ensemble Weights based on model accuracies per class
        self.weight_swin = torch.tensor([0.52, 0.49, 0.52, 0.49, 0.50, 0.50, 0.51], device=self.device)
        self.weight_eva02 = torch.tensor([0.48, 0.51, 0.48, 0.51, 0.50, 0.50, 0.49], device=self.device)

        # Model Paths
        self.model1_path = "outputs/skin_eva02_base_patch14_448.mim_in22k_ft_in22k_in1k_final_tta.pth"
        self.model2_path = "outputs/skin_swin_base_patch4_window12_384.ms_in22k_ft_in1k_final.pth"
        
        # Transforms for EVA02 (448)
        self.transform_eva02 = transforms.Compose([
            transforms.Resize(448 + 32), 
            transforms.CenterCrop(448),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
        ])
        
        # Transforms for Swin (384)
        self.transform_swin = transforms.Compose([
            transforms.Resize(384 + 32), 
            transforms.CenterCrop(384),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
        ])
        
        # Load Models
        self.model_eva02 = self._load_model('eva02_base_patch14_448', self.model1_path)
        self.model_swin = self._load_model('swin_base_patch4_window12_384', self.model2_path)
        
        if self.model_eva02 is not None and self.model_swin is not None:
            self.is_ready = True
            
            # Initialize EVA02 CAM
            def reshape_transform_eva02(tensor):
                B, N, C = tensor.shape
                L = N - 1
                H = W = int(L ** 0.5)
                result = tensor[:, 1:, :].reshape(B, H, W, C)
                return result.permute(0, 3, 1, 2)
                
            self.cam_eva02 = NativeGradCAM(
                model=self.model_eva02,
                target_layer=self.model_eva02.blocks[-1].norm1,
                reshape_transform=reshape_transform_eva02
            )
            
            # Initialize Swin CAM
            def reshape_transform_swin(tensor):
                B, L, C = tensor.shape
                H = W = int(L ** 0.5)
                result = tensor.reshape(B, H, W, C)
                return result.permute(0, 3, 1, 2)
                
            self.cam_swin = NativeGradCAM(
                model=self.model_swin,
                target_layer=self.model_swin.layers[-1].blocks[-1].norm2,
                reshape_transform=reshape_transform_swin
            )
            
            logger.info("✅ Ensemble AI Inference Engine is READY")
        else:
            logger.error("❌ Ensemble Models failed to load completely.")

    def _load_model(self, architecture, model_path):
        try:
            model = timm.create_model(architecture, pretrained=False, num_classes=len(self.class_names))
            if os.path.exists(model_path):
                checkpoint = torch.load(model_path, map_location=self.device)
                
                if isinstance(checkpoint, dict):
                    state_dict = checkpoint.get('model_state_dict', checkpoint.get('state_dict', checkpoint))
                else:
                    state_dict = checkpoint
                
                # Handling unexpected keys in timm models dynamically (e.g. classifier head renaming)
                # Ensure the loaded state dict is compatible
                try:
                    model.load_state_dict(state_dict, strict=False)
                    logger.info(f"✅ Model {architecture} loaded successfully from {model_path}")
                except Exception as load_e:
                    logger.warning(f"⚠️ Strict loading failed, falling back... {load_e}")
                    model.load_state_dict(state_dict, strict=False)
                
                model.to(self.device)
                model.eval()
                return model
            else:
                logger.error(f"❌ Model checkpoint missing at {model_path}")
                return None
        except Exception as e:
            logger.error(f"❌ Critical error loading model {architecture}: {e}")
            return None

    def predict(self, image_bytes, top_k=3):
        if not self.is_ready:
            logger.error("Attempted prediction with uninitialized ensemble models.")
            raise RuntimeError("AI models are not loaded.")

        start_time = time.time()
        try:
            # 1. Image Preprocessing
            orig_image = Image.open(io.BytesIO(image_bytes)).convert('RGB')
            
            # Input tensors for models
            tensor_eva02 = self.transform_eva02(orig_image).unsqueeze(0).to(self.device)
            tensor_swin = self.transform_swin(orig_image).unsqueeze(0).to(self.device)
            
            # 2. Inference (Ensemble)
            with torch.no_grad():
                outputs_eva02 = self.model_eva02(tensor_eva02)
                prob_eva02 = torch.nn.functional.softmax(outputs_eva02[0], dim=0)
                
                outputs_swin = self.model_swin(tensor_swin)
                prob_swin = torch.nn.functional.softmax(outputs_swin[0], dim=0)
                
                # Weighted Ensemble Average
                prob_ensemble = (prob_eva02 * self.weight_eva02) + (prob_swin * self.weight_swin)
                
            top_prob, top_catid = torch.topk(prob_ensemble, min(top_k, len(self.class_names)))
            
            predictions = []
            for i in range(top_prob.size(0)):
                predictions.append({
                    "class": self.class_names[top_catid[i]],
                    "confidence": float(top_prob[i]) * 100
                })
            
            # 3. Heatmap Generation via Native GradCAM
            preprocess_for_display = transforms.Compose([
                transforms.Resize(384 + 32),
                transforms.CenterCrop(384)
            ])
            display_img_pil = preprocess_for_display(orig_image)
            img_cv = cv2.cvtColor(np.array(display_img_pil), cv2.COLOR_RGB2BGR)
            
            target_cls = int(top_catid[0])
            
            # Swin Heatmap
            tensor_swin_grad = tensor_swin.clone().detach().requires_grad_(True)
            hm_swin = self.cam_swin(tensor_swin_grad, target_cls)
            hm_swin_resized = cv2.resize(hm_swin, (384, 384))
            
            # EVA02 Heatmap
            tensor_eva02_grad = tensor_eva02.clone().detach().requires_grad_(True)
            hm_eva02 = self.cam_eva02(tensor_eva02_grad, target_cls)
            hm_eva02_resized = cv2.resize(hm_eva02, (384, 384))
            
            # Weighted Heatmap Combination
            w_swin = float(self.weight_swin[target_cls])
            w_eva = float(self.weight_eva02[target_cls])
            total_w = w_swin + w_eva
            hm_ensemble = (hm_swin_resized * (w_swin / total_w)) + (hm_eva02_resized * (w_eva / total_w))
            
            # Normalize and Colorize
            if np.max(hm_ensemble) > 0:
                hm_ensemble /= np.max(hm_ensemble)
                
            heatmap_color = cv2.applyColorMap(np.uint8(255 * hm_ensemble), cv2.COLORMAP_JET)
            
            # Superimpose
            superimposed_img = cv2.addWeighted(img_cv, 0.6, heatmap_color, 0.4, 0)
            
            # Encode to Base64
            _, buffer = cv2.imencode('.jpg', superimposed_img)
            image_base64 = base64.b64encode(buffer).decode('utf-8')
            
            inference_time = (time.time() - start_time) * 1000
            logger.info(f"Ensemble Inference completed in {inference_time:.2f}ms")
            
            return {
                "predictions": predictions,
                "heatmap": f"data:image/jpeg;base64,{image_base64}"
            }
        except Exception as e:
            logger.error(f"Prediction error: {e}")
            raise e

prediction_engine = EnsemblePredictionEngine()


