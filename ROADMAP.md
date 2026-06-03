# Model Eğitim Süreci, Denemeler ve Ensemble Learning Yaklaşımı

Bu bölümde dermatolojik hastalık sınıflandırma projesi kapsamında kullanılan derin öğrenme modelleri, eğitim sürecinde yapılan denemeler, karşılaşılan problemler, elde edilen çıktılar ve ensemble learning yaklaşımı açıklanmaktadır. Model geliştirme süreci boyunca temel hedef, dermatolojik görüntüler üzerinden yedi ana sınıf için daha yüksek doğruluk ve daha dengeli sınıf başarımı elde etmektir.

## 1. Problem Yapısı ve Sınıflar

Projede görüntü tabanlı dermatolojik hastalık sınıflandırması yapılmıştır. Modelin tahmin etmesi beklenen sınıflar şu şekildedir:

* allergic
* autoimmune
* benign
* infectious
* inflam_acne
* pigmentation
* premalignant

Bu sınıflar arasında görsel olarak birbirine oldukça yakın örnekler bulunmaktadır. Özellikle `allergic`, `infectious`, `inflam_acne` ve `autoimmune` sınıfları arasında; ayrıca `benign`, `pigmentation` ve `premalignant` sınıfları arasında belirgin karışmalar gözlemlenmiştir. Bu durum, model başarımını doğrudan etkileyen temel zorluklardan biri olmuştur.

## 2. Kullanılan Modeller

Model eğitim sürecinde farklı mimariler denenmiş ve karşılaştırılmıştır. Bu modellerin seçilmesindeki amaç, farklı mimari yapıların dermatolojik görüntüler üzerindeki genelleme başarısını gözlemlemektir.

### 2.1 Swin Transformer

İlk güçlü denemelerden biri Swin Transformer tabanlı model ile yapılmıştır. Kullanılan model Transformer tabanlı bir görsel sınıflandırma yaklaşımı sunmaktadır. Swin Transformer, görüntüyü pencerelere bölerek yerel ve hiyerarşik özellik çıkarımı yapabilen güçlü bir mimaridir.

Kullanılan model dosyası:

```text
skin_swin_base_patch4_window12_384.ms_in22k_ft_in1k_final.pth
```

Bu modelde iki aşamalı eğitim stratejisi uygulanmıştır:

1. İlk aşamada yalnızca classifier/head katmanı eğitilmiştir.
2. İkinci aşamada tüm model açılarak fine-tuning yapılmıştır.

Elde edilen validation sonuçlarında modelin genel olarak öğrendiği, ancak belirli sınıflarda karışmaların devam ettiği görülmüştür. Swin tabanlı eğitim sonucunda validation tarafında yaklaşık olarak %76 civarında overall accuracy ve %72 civarında macro F1 değeri elde edilmiştir. Confusion matrix incelendiğinde özellikle `inflam_acne`, `allergic`, `infectious` ve `benign` sınıflarında hataların yoğunlaştığı görülmüştür.

### 2.2 EVA-02

Daha güçlü bir backbone denemek amacıyla EVA-02 tabanlı model de denenmiştir. Bu denemede kullanılan model:

```python
MODEL_NAME = "eva02_base_patch14_448.mim_in22k_ft_in22k_in1k"
IMG_SIZE = 448
```

Kullanılan model dosyası:

```text
skin_eva02_base_patch14_448.mim_in22k_ft_in22k_in1k_final_tta.pth
```

EVA-02 modelinin daha yüksek kapasiteli bir mimari olması nedeniyle Swin Transformer’a göre daha iyi sonuç verebileceği düşünülmüştür. Ancak elde edilen sonuçlar beklenen seviyede olmamıştır. Eğitim eğrilerinde train loss düzenli şekilde düşmesine rağmen validation loss belirli bir seviyede takılmış ve son epoch’lara doğru tekrar yükselme eğilimi göstermiştir.

Bu durum, modelin eğitim verisini öğrendiğini ancak validation verisine aynı başarıyla genelleyemediğini göstermiştir. EVA-02 denemesinde TTA ile elde edilen confusion matrix sonuçlarına göre validation tarafında yaklaşık %75 civarında overall accuracy elde edilmiştir. Macro F1 değeri de Swin Transformer sonucuna göre belirgin bir artış göstermemiştir.

Bu sonuç, daha büyük ve güçlü bir model kullanmanın tek başına başarıyı artırmadığını göstermiştir. Özellikle veri kalitesi, sınıf ayrımları ve train-validation dağılım farkları model performansında daha belirleyici olmuştur.

### 2.3 ConvNeXt

ConvNeXt modeli, CNN tabanlı güçlü bir modern mimari olarak değerlendirilmiştir. ConvNeXt’in Swin ve EVA-02’ye göre daha hafif ve bazı görüntü sınıflandırma problemlerinde daha stabil olabilmesi nedeniyle alternatif model olarak ele alınmıştır.

ConvNeXt için değerlendirilen model:

```python
MODEL_NAME = "convnext_tiny.fb_in22k_ft_in1k"
```

Ancak mevcut final ensemble yapısında ConvNeXt kullanılmamıştır. ConvNeXt yalnızca alternatif model adayı olarak değerlendirilmiş, final ensemble learning yapısı Swin Transformer ve EVA-02 modelleri üzerinden kurulmuştur.

## 3. Eğitim Stratejisi

Model eğitimlerinde genel olarak iki aşamalı eğitim yaklaşımı uygulanmıştır.

### 3.1 Phase 1 — Sadece Head Eğitimi

İlk aşamada pretrained modelin backbone kısmı dondurulmuş, yalnızca son sınıflandırıcı katman eğitilmiştir. Bu aşamanın amacı, modelin yeni sınıf sayısına hızlı ve stabil şekilde uyum sağlamasıdır.

Phase 1 sırasında modelin temel sınıf ayrımını öğrenmeye başladığı görülmüştür. Özellikle MixUp kapatıldıktan sonra Phase 1 sonunda validation macro F1 değerinin yaklaşık 0.61 seviyesine kadar çıkabildiği gözlemlenmiştir.

### 3.2 Phase 2 — Full Fine-Tuning

İkinci aşamada tüm model katmanları açılarak fine-tuning yapılmıştır. Bu aşamada modelin dermatolojik görüntülerde daha ayrıntılı özellikleri öğrenmesi hedeflenmiştir.

Ancak Phase 2 başında bazı denemelerde validation performansında ani düşüşler görülmüştür. Bunun temel nedenlerinden birinin backbone learning rate değerinin yüksek kalması olabileceği değerlendirilmiştir. Özellikle büyük pretrained modellerde tüm katmanlar açıldığında yüksek learning rate, önceden öğrenilmiş ağırlıkları fazla sarsabilmektedir.

Bu nedenle Phase 2 için daha kontrollü bir öğrenme oranı önerilmiştir:

```python
opt2 = torch.optim.AdamW([
    {"params": backbone_p, "lr": 3e-5},
    {"params": head_p,     "lr": 3e-4},
], weight_decay=5e-4)
```

## 4. MixUp Denemesi

Eğitim sürecinde MixUp kullanımı da değerlendirilmiştir. MixUp, iki farklı görüntüyü ve etiketlerini belirli oranlarda karıştırarak modelin daha yumuşak karar sınırları öğrenmesini amaçlayan bir veri artırma tekniğidir.

Ancak bu projede sınıflar görsel olarak zaten birbirine yakın olduğu için MixUp’ın faydası sınırlı kalmıştır. Özellikle şu sınıflar arasında doğal görsel benzerlikler bulunmaktadır:

```text
allergic ↔ inflam_acne ↔ infectious ↔ autoimmune
benign ↔ pigmentation ↔ premalignant
```

Bu nedenle MixUp’ın bu sınıflar arasındaki karar sınırlarını daha da bulanıklaştırabileceği değerlendirilmiştir. Yapılan değerlendirmeler sonucunda daha temiz bir baseline elde etmek amacıyla MixUp kapatılmıştır:

```python
use_mixup=False
```

MixUp kapatıldıktan sonra modelin sınıf ayrımlarını daha net öğrenebilmesi hedeflenmiştir.

## 5. TTA — Test Time Augmentation

Model değerlendirme sürecine Test Time Augmentation eklenmiştir. TTA, eğitim sonrasında inference aşamasında aynı görüntünün farklı dönüştürülmüş versiyonlarını modele vererek tahmin olasılıklarının ortalamasını almayı amaçlar.

İlk olarak şu TTA yaklaşımları değerlendirilmiştir:

* Orijinal görüntü
* Horizontal flip
* Vertical flip
* Horizontal + vertical flip

Ancak vertical flip’in dermatolojik görüntülerde her zaman faydalı olmayabileceği değerlendirilmiştir. Bu nedenle daha güvenli ve sade bir TTA yaklaşımı olarak yalnızca horizontal flip kullanımı tercih edilmiştir.

Kullanılan sade TTA yapısı:

```python
@torch.no_grad()
def predict_tta(model, imgs):
    logits_list = []

    # Original
    logits_list.append(model(imgs))

    # Horizontal flip
    logits_list.append(model(torch.flip(imgs, dims=[3])))

    probs_list = [F.softmax(logits, dim=1) for logits in logits_list]
    mean_probs = torch.stack(probs_list, dim=0).mean(dim=0)

    return mean_probs
```

TTA, eğitim sürecini değiştirmemiştir. Yalnızca validation/test değerlendirme aşamasında kullanılmıştır. Ancak EVA-02 denemesinde TTA’nın tüm sınıflarda eşit şekilde iyileşme sağlamadığı görülmüştür. Bazı sınıflarda iyileşme olurken bazı sınıflarda recall değerleri düşmüştür. Bu nedenle TTA’nın final sistemde kullanılmasına karar verilirken yalnızca overall accuracy değil, macro F1 ve sınıf bazlı recall değerleri de dikkate alınmalıdır.

## 6. Elde Edilen Çıktılar

Model eğitimlerinde confusion matrix, training curves ve rastgele test görselleri üzerinden değerlendirme yapılmıştır.

### 6.1 Training Curves

Eğitim eğrilerinde genel olarak train loss değerinin düzenli şekilde düştüğü gözlemlenmiştir. Buna karşılık validation loss belirli bir noktadan sonra plato yapmış ve bazı denemelerde tekrar yükselmiştir.

Bu durum modelin train verisine uyum sağladığını ancak validation tarafında genelleme probleminin devam ettiğini göstermiştir.

Özellikle EVA-02 denemesinde:

* Train loss düzenli şekilde azalmıştır.
* Validation loss 1.10–1.20 bandında sıkışmıştır.
* Validation accuracy ve macro F1 yaklaşık 0.70–0.72 bandına kadar çıkmıştır.
* Sonrasında belirgin bir sıçrama elde edilememiştir.

Bu sonuç, model kapasitesinden ziyade veri yapısı ve sınıf ayrımı problemlerinin daha baskın olduğunu göstermiştir.

### 6.2 Confusion Matrix Analizi

Confusion matrix çıktılarında bazı sınıfların daha başarılı tahmin edildiği, bazı sınıflarda ise karışmaların devam ettiği görülmüştür.

EVA-02 TTA confusion matrix sonucunda yaklaşık sınıf bazlı recall değerleri şu şekilde gözlemlenmiştir:

| Sınıf        | Yaklaşık Recall | Değerlendirme                                            |
| ------------ | --------------: | -------------------------------------------------------- |
| allergic     |            0.67 | Düşük, özellikle infectious ve inflam_acne ile karışıyor |
| autoimmune   |            0.73 | Orta seviyede başarılı                                   |
| benign       |            0.67 | pigmentation ve premalignant ile karışıyor               |
| infectious   |            0.75 | Görece daha iyi                                          |
| inflam_acne  |            0.63 | En problemli sınıflardan biri                            |
| pigmentation |            0.83 | Başarılı                                                 |
| premalignant |            0.79 | Başarılı fakat pigmentation ile karışıyor                |

Bu sonuçlara göre en problemli sınıflar:

```text
inflam_acne
allergic
benign
```

olarak değerlendirilmiştir.

En sık gözlemlenen karışmalar:

```text
allergic → inflam_acne
allergic → infectious
inflam_acne → infectious
benign → pigmentation
benign → premalignant
premalignant → pigmentation
pigmentation → premalignant
```

şeklindedir.

### 6.3 Rastgele Test Görselleri

Rastgele 16 test görüntüsü üzerinde yapılan örnek değerlendirmede 12 görüntünün doğru tahmin edildiği görülmüştür. Bu örnek görselleştirmede modelin bazı görüntülerde yüksek güvenle doğru tahmin yaptığı, bazı görüntülerde ise yüksek güvenle yanlış sınıfa yöneldiği gözlemlenmiştir.

Bu durum, modelin bazı sınıflarda güçlü ayrım yapabildiğini; ancak görsel olarak benzer sınıflarda yanlış tahminleri yüksek güvenle üretebildiğini göstermektedir.

## 7. Karşılaşılan Problemler

Model eğitim sürecinde birkaç temel problem öne çıkmıştır.

### 7.1 Sınıflar Arası Görsel Benzerlik

Dermatolojik görüntülerde bazı hastalık grupları görsel olarak birbirine oldukça benzerdir. Bu durum modelin özellikle inflamatuvar, alerjik ve enfeksiyöz sınıfları ayırmasını zorlaştırmıştır.

### 7.2 Veri Dengesizliği

Bazı sınıflarda örnek sayısı daha düşük kalmıştır. Özellikle `inflam_acne` ve `allergic` sınıflarında ham veri miktarının daha sınırlı olması model performansını olumsuz etkilemiştir.

### 7.3 Validation Loss Plato Problemi

Eğitim sırasında train loss düşmesine rağmen validation loss belirli bir seviyede takılmıştır. Bu durum overfitting veya train-validation veri dağılımı farkı ihtimalini göstermektedir.

### 7.4 Büyük Modelin Beklenen Katkıyı Sağlamaması

EVA-02 gibi daha büyük ve güçlü bir model denenmesine rağmen Swin Transformer’a göre anlamlı bir performans artışı elde edilememiştir. Bu durum, problemin yalnızca model mimarisiyle çözülemeyeceğini göstermiştir.

### 7.5 TTA’nın Sınıf Bazlı Dengesiz Etkisi

TTA bazı sınıflarda iyileşme sağlarken bazı sınıflarda recall değerlerini düşürebilmiştir. Bu nedenle TTA’nın doğrudan final çözüm olarak kabul edilmesi yerine sınıf bazlı etkisinin dikkatli analiz edilmesi gerektiği görülmüştür.

## 8. Ensemble Learning Yaklaşımı

Tek bir modelle hedeflenen %85+ doğruluk seviyesine ulaşılamadığı için ensemble learning yaklaşımı değerlendirilmiştir. Ensemble learning, birden fazla modelin tahminlerini birleştirerek daha kararlı ve genellenebilir sonuçlar üretmeyi amaçlar.

Bu projede ensemble learning için yalnızca iki model kullanılmıştır:

* Swin Transformer
* EVA-02

Kullanılan model dosyaları şu şekildedir:

```text
skin_swin_base_patch4_window12_384.ms_in22k_ft_in1k_final.pth
skin_eva02_base_patch14_448.mim_in22k_ft_in22k_in1k_final_tta.pth
```

Swin Transformer modeli, proje sürecinde daha stabil sonuçlar veren temel model olarak değerlendirilmiştir. EVA-02 modeli ise daha yüksek kapasiteli bir alternatif model olarak denenmiş ve ensemble yapısına ikinci model olarak dahil edilmiştir.

Ensemble yaklaşımında iki modelin sınıf olasılıkları birleştirilmiştir. Bu işlemde her modelin ürettiği softmax olasılıkları alınarak ortalama tahmin değeri hesaplanmıştır. Son sınıf tahmini, ortalama olasılığı en yüksek olan sınıf üzerinden belirlenmiştir.

Örnek soft voting yaklaşımı şu şekildedir:

```python
final_probs = (
    0.5 * probs_swin +
    0.5 * probs_eva
)

final_pred = final_probs.argmax(dim=1)
```

Bu yöntemde Swin Transformer ve EVA-02 modellerine eşit ağırlık verilmiştir. Amaç, iki farklı mimarinin öğrendiği özellikleri birleştirerek tek model tahminlerine göre daha dengeli ve kararlı bir sonuç elde etmektir.

Swin Transformer ve EVA-02 modelleri farklı mimari yapılara sahiptir. Swin Transformer pencere tabanlı attention mekanizmasıyla hiyerarşik görsel özellikler çıkarırken, EVA-02 daha yüksek kapasiteli transformer tabanlı bir görsel temsil öğrenme yaklaşımı sunmaktadır. Bu nedenle iki modelin bazı örneklerde farklı hatalar yapabileceği ve ensemble sonucunda bu hataların bir kısmının dengelenebileceği düşünülmüştür.

Ancak ensemble learning yaklaşımı, veri setindeki temel problemleri tamamen ortadan kaldırmamaktadır. Confusion matrix sonuçlarında görüldüğü üzere özellikle aşağıdaki sınıf gruplarında karışmalar devam etmektedir:

```text
allergic ↔ inflam_acne ↔ infectious ↔ autoimmune
benign ↔ pigmentation ↔ premalignant
```

Bu nedenle ensemble yapısı model tahminlerini daha kararlı hale getirse de, nihai başarımı sınırlayan ana faktörlerin veri kalitesi, sınıf ayrımı ve bazı sınıflardaki görsel benzerlikler olduğu değerlendirilmiştir.

Bu aşamada ensemble yapısı, projede kullanılan final inference yaklaşımı olarak değerlendirilmiştir. Ancak ensemble sonucunun güvenilir şekilde yorumlanabilmesi için yalnızca overall accuracy değil, macro F1, sınıf bazlı recall ve confusion matrix sonuçları birlikte incelenmelidir.

## 9. Genel Değerlendirme

Yapılan model eğitimleri sonucunda proje kapsamında güçlü bir görüntü sınıflandırma baseline’ı oluşturulmuştur. Swin Transformer ve EVA-02 gibi güçlü mimariler denenmiş, TTA entegrasyonu yapılmış ve ConvNeXt alternatif model olarak değerlendirilmiştir.

Ancak elde edilen sonuçlar hedeflenen %85+ doğruluk seviyesinin altında kalmıştır. Bu durumun temel nedenleri şu şekilde değerlendirilmiştir:

* Sınıflar arasındaki görsel benzerlikler
* Bazı sınıflarda veri miktarının düşük olması
* Veri kalitesi ve olası etiket belirsizlikleri
* Train-validation dağılım farkı
* Büyük model kullanımının tek başına yeterli olmaması
* Bazı sınıflarda modelin yüksek güvenle yanlış tahmin yapması

Bu süreçte elde edilen en önemli bulgu, performans darboğazının yalnızca model mimarisinden kaynaklanmadığıdır. Daha güçlü model kullanımı beklenen sıçramayı sağlamamıştır. Bu nedenle sonraki iyileştirme adımlarında model değiştirmekten önce veri kalitesi, sınıf dengesi ve hatalı örnek analizi üzerine odaklanılması gerektiği sonucuna varılmıştır.

## 10. Sonuç

Model eğitim sürecinde farklı mimariler ve inference stratejileri denenmiştir. Swin Transformer ve EVA-02 modelleriyle yapılan deneyler, modelin dermatolojik görüntülerden anlamlı özellikler öğrenebildiğini ancak bazı sınıflarda karışmaların devam ettiğini göstermiştir.

TTA entegrasyonu teknik olarak başarıyla yapılmış, ancak sınıf bazlı etkisinin her zaman olumlu olmadığı görülmüştür. MixUp kullanımının ise bu problemde sınıflar arasındaki görsel sınırları daha da bulanıklaştırabileceği değerlendirilmiş ve kapatılması uygun görülmüştür.

Ensemble learning yaklaşımı, final başarıyı artırmak için Swin Transformer ve EVA-02 modelleri üzerinden uygulanmıştır. Bu yaklaşımda iki modelin softmax olasılıkları birleştirilerek daha kararlı tahminler elde edilmesi hedeflenmiştir.

Genel olarak mevcut sonuçlar, projenin model geliştirme sürecinde önemli bir deneysel aşamaya ulaştığını; ancak %85+ doğruluk hedefi için veri temizliği, sınıf bazlı hata analizi ve problemli sınıfların güçlendirilmesi gerektiğini göstermektedir.
