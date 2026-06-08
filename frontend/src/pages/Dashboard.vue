<template>
  <div class="min-h-screen bg-gradient-to-tr from-indigo-50/15 via-[#fafafc] to-purple-50/15 text-gray-900 font-sans pb-32">
    <!-- Header -->
    <header class="bg-white/80 backdrop-blur-xl border-b border-gray-250/30 sticky top-0 z-40 shadow-[0_4px_20px_-5px_rgba(0,0,0,0.015)]">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4 flex items-center justify-between">
        <div class="flex items-center space-x-3 group cursor-pointer">
          <div class="bg-gradient-to-br from-indigo-500 to-indigo-700 p-2.5 rounded-xl text-white shadow-[0_4px_15px_rgba(99,102,241,0.2)] group-hover:scale-105 transition-all duration-300">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 3v2m6-2v2M9 19v2m6-2v2M5 9H3m2 6H3m18-6h-2m2 6h-2M7 19h10a2 2 0 002-2V7a2 2 0 00-2-2H7a2 2 0 00-2 2v10a2 2 0 002 2zM9 9h6v6H9V9z"></path></svg>
          </div>
          <div>
            <div class="flex items-center gap-2">
              <h1 class="text-lg font-black text-gray-900 leading-tight tracking-tight">{{ $t('app.title') }}</h1>
              <span class="bg-indigo-50 text-indigo-700 text-[9px] px-2.5 py-0.5 rounded-full font-bold border border-indigo-100 shadow-sm uppercase tracking-wide">CDSS PORTALI</span>
            </div>
            <p class="text-[9px] text-indigo-500 font-bold tracking-wider uppercase">{{ $t('app.subtitle') }}</p>
          </div>
        </div>
        <div class="flex items-center space-x-4">
          <div class="inline-flex items-center p-0.5 bg-gray-100 rounded-full border border-gray-200/50 shadow-inner">
            <button @click="$i18n.locale = 'tr'" :class="$i18n.locale === 'tr' ? 'bg-white text-indigo-600 shadow-sm' : 'text-gray-500 hover:text-gray-800'" class="px-3.5 py-1.5 text-xs font-bold rounded-full transition-all duration-300">TR</button>
            <button @click="$i18n.locale = 'en'" :class="$i18n.locale === 'en' ? 'bg-white text-indigo-600 shadow-sm' : 'text-gray-500 hover:text-gray-800'" class="px-3.5 py-1.5 text-xs font-bold rounded-full transition-all duration-300">EN</button>
          </div>
          <span class="inline-flex items-center px-3 py-1.5 rounded-xl text-xs font-bold bg-indigo-50 text-indigo-700 border border-indigo-100/60 shadow-sm hidden sm:inline-flex">
            <span class="w-1.5 h-1.5 bg-emerald-500 rounded-full mr-2 animate-pulse"></span>
            {{ $t('app.online') }}
          </span>
          <router-link to="/history" class="p-2 text-gray-400 hover:text-indigo-600 hover:bg-indigo-50/50 rounded-xl transition-all duration-200" :title="$t('nav.home')">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
          </router-link>
          <button @click="handleLogout" class="p-2 text-gray-400 hover:text-red-500 hover:bg-red-50/50 rounded-xl transition-all duration-200" :title="$t('login.submit')">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.2" d="M17 16l4-4m0 0l-4-4m4 4H7m6 4v1a3 3 0 01-3 3H6a3 3 0 01-3-3V7a3 3 0 013-3h4a3 3 0 013 3v1"></path></svg>
          </button>
        </div>
      </div>
    </header>


    <!-- Loading Overlay -->
    <div v-if="store.isAnalyzing" class="fixed inset-0 z-50 flex items-center justify-center bg-gray-900/60 backdrop-blur-md">
      <div class="bg-white rounded-2xl p-8 max-w-sm w-full shadow-2xl text-center">
        <div class="relative w-20 h-20 mx-auto mb-6">
          <div class="absolute inset-0 border-4 border-indigo-100 rounded-full"></div>
          <div class="absolute inset-0 border-4 border-indigo-600 rounded-full border-t-transparent animate-spin"></div>
        </div>
        <h3 class="text-xl font-bold text-gray-900 mb-2">{{ $t('action.processing') }}</h3>
        <p class="text-sm text-gray-500 mb-6">{{ $t('dashboard.howItWorksDesc') }}</p>
        
        <div class="space-y-3">
          <div class="flex items-center gap-3 text-left p-3 rounded-lg border transition-colors" :class="store.currentStep === 'uploading' ? 'border-indigo-200 bg-indigo-50' : 'border-gray-100'">
            <div class="w-2 h-2 rounded-full" :class="store.currentStep === 'uploading' ? 'bg-indigo-600 animate-pulse' : 'bg-gray-300'"></div>
            <span class="text-xs font-bold uppercase tracking-wider" :class="store.currentStep === 'uploading' ? 'text-indigo-700' : 'text-gray-400'">1. {{ $t('action.ready') }}</span>
          </div>
          <div class="flex items-center gap-3 text-left p-3 rounded-lg border transition-colors" :class="store.currentStep === 'analyzing' ? 'border-indigo-200 bg-indigo-50' : 'border-gray-100'">
            <div class="w-2 h-2 rounded-full" :class="store.currentStep === 'analyzing' ? 'bg-indigo-600 animate-pulse' : 'bg-gray-300'"></div>
            <span class="text-xs font-bold uppercase tracking-wider" :class="store.currentStep === 'analyzing' ? 'text-indigo-700' : 'text-gray-400'">2. {{ $t('action.analyzingBtn') }}</span>
          </div>
          <div class="flex items-center gap-3 text-left p-3 rounded-lg border transition-colors" :class="store.currentStep === 'finishing' ? 'border-indigo-200 bg-indigo-50' : 'border-gray-100'">
            <div class="w-2 h-2 rounded-full" :class="store.currentStep === 'finishing' ? 'bg-indigo-600 animate-pulse' : 'bg-gray-300'"></div>
            <span class="text-xs font-bold uppercase tracking-wider" :class="store.currentStep === 'finishing' ? 'text-indigo-700' : 'text-gray-400'">3. {{ $t('results.ragContext') }}</span>
          </div>
        </div>
      </div>
    </div>



    <!-- Main Content -->
    <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10">
      <div class="text-center mb-10">
        <h2 class="text-3xl font-extrabold text-gray-900 sm:text-4xl tracking-tight">
          {{ $t('dashboard.title') }}
        </h2>
        <p class="mt-4 text-lg text-gray-500 max-w-2xl mx-auto leading-relaxed">
          {{ $t('dashboard.subtitle') }}
        </p>
      </div>

      <!-- Upload Grid -->
      <div class="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
        <UploadCard 
          type="image" 
          :title="$t('dashboard.imgTitle')" 
          :description="$t('dashboard.imgDesc')"
          accept="image/jpeg, image/jpg, image/png, image/webp, image/bmp"
          @file-selected="(f) => store.setImageFile(f)"
          @error="showError"
          :file="store.imageFile"
          @remove="store.setImageFile(null)"
        >
          <template #icon>
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z"></path></svg>
          </template>
        </UploadCard>
        
        <UploadCard 
          type="pdf" 
          :title="$t('dashboard.pdfTitle')" 
          :description="$t('dashboard.pdfDesc')"
          accept="application/pdf"
          @file-selected="(f) => store.setPdfFile(f)"
          @error="showError"
          :file="store.pdfFile"
          @remove="store.setPdfFile(null)"
        >
          <template #icon>
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path></svg>
          </template>
        </UploadCard>
        
        <UploadCard 
          type="combined" 
          :title="$t('dashboard.multiTitle')" 
          :description="$t('dashboard.multiDesc')"
          accept="image/jpeg, image/jpg, image/png, image/webp, image/bmp, application/pdf"
          @file-selected="handleCombinedSelected"
          @error="showError"
          :files="store.combinedFiles"
          @remove="(index) => store.combinedFiles.splice(index, 1)"
          :highlight="true"
        >
           <template #icon>
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M19.428 15.428a2 2 0 00-1.022-.547l-2.387-.477a6 6 0 00-3.86.517l-.318.158a6 6 0 01-3.86.517L6.05 15.21a2 2 0 00-1.806.547M8 4h8l-1 1v5.172a2 2 0 00.586 1.414l5 5c1.26 1.26.367 3.414-1.415 3.414H4.828c-1.782 0-2.674-2.154-1.414-3.414l5-5A2 2 0 009 10.172V5L8 4z"></path></svg>
          </template>
        </UploadCard>
      </div>
      
      <!-- Info Section -->
      <div class="bg-gradient-to-r from-indigo-50/60 to-purple-50/40 border border-indigo-100/50 shadow-[0_4px_25px_-5px_rgba(99,102,241,0.05)] rounded-2xl p-6 mt-12 flex items-start gap-4 hover:shadow-[0_8px_30px_rgba(99,102,241,0.08)] transition-all duration-300">
        <div class="mt-0.5 p-2 bg-indigo-100/50 text-indigo-600 rounded-xl">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
        </div>
        <div>
          <h4 class="text-sm font-bold text-indigo-950">{{ $t('dashboard.howItWorksTitle') }}</h4>
          <p class="text-sm text-gray-600 mt-1.5 leading-relaxed">{{ $t('dashboard.howItWorksDesc') }}</p>
        </div>
      </div>

      <!-- Action Bar -->
      <ActionBar 
        :is-valid="canAnalyze" 
        :is-analyzing="store.isAnalyzing" 
        @analyze="handleAnalyze" 
      />
      
      <!-- Toast/Error Messages -->
      <transition 
        enter-active-class="transform ease-out duration-300 transition" 
        enter-from-class="translate-y-2 opacity-0 sm:translate-y-0 sm:translate-x-2" 
        enter-to-class="translate-y-0 opacity-100 sm:translate-x-0" 
        leave-active-class="transition ease-in duration-100" 
        leave-from-class="opacity-100" 
        leave-to-class="opacity-0"
      >
        <div v-if="errorMsg" class="fixed top-24 right-4 z-50 rounded-lg bg-red-50 p-4 shadow-lg border border-red-200 max-w-sm w-full pointer-events-auto">
          <div class="flex">
            <div class="flex-shrink-0">
              <svg class="h-5 w-5 text-red-400" viewBox="0 0 20 20" fill="currentColor"><path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clip-rule="evenodd" /></svg>
            </div>
            <div class="ml-3">
              <p class="text-sm font-medium text-red-800">{{ errorMsg }}</p>
            </div>
            <div class="ml-auto pl-3">
              <button @click="errorMsg = ''" class="inline-flex rounded-md bg-red-50 text-red-500 hover:bg-red-100 focus:outline-none focus:ring-2 focus:ring-red-600 focus:ring-offset-2">
                <span class="sr-only">Dismiss</span>
                <svg class="h-5 w-5" viewBox="0 0 20 20" fill="currentColor"><path fill-rule="evenodd" d="M4.293 4.293a1 1 0 011.414 0L10 8.586l4.293-4.293a1 1 0 111.414 1.414L11.414 10l4.293 4.293a1 1 0 01-1.414 1.414L10 11.414l-4.293 4.293a1 1 0 01-1.414-1.414L8.586 10 4.293 5.707a1 1 0 010-1.414z" clip-rule="evenodd" /></svg>
              </button>
            </div>
          </div>
        </div>
      </transition>
    </main>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useI18n } from 'vue-i18n'
import { useAnalysisStore } from '../stores/analysis'
import UploadCard from '../components/upload/UploadCard.vue'
import ActionBar from '../components/common/ActionBar.vue'

const { t } = useI18n()
const router = useRouter()
const store = useAnalysisStore()

// State
const errorMsg = ref('')
const isDemoMode = ref(false)

// Lifecycle
import { onMounted } from 'vue'
import axios from 'axios'

onMounted(async () => {
  try {
    const apiBase = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api'
    const healthBase = apiBase.replace('/api', '/health')
    const res = await axios.get(healthBase)
    isDemoMode.value = res.data.demo_mode
  } catch (e) {
    console.warn("Could not fetch system status")
  }
})

// Computed validation
const canAnalyze = computed(() => {

  return store.imageFile !== null || 
         store.pdfFile !== null || 
         store.combinedFiles.length > 0
})

// Methods
import { useAuthStore } from '../stores/auth'
const auth = useAuthStore()

const handleCombinedSelected = (files) => {
  const newFiles = Array.from(files)
  store.setCombinedFiles([...store.combinedFiles, ...newFiles].slice(0, 2))
}

const handleLogout = () => {
  auth.logout()
  router.push('/login')
}


const showError = (msg) => {
  errorMsg.value = msg
  setTimeout(() => {
    errorMsg.value = ''
  }, 4000)
}

const handleAnalyze = async () => {
  if (!canAnalyze.value) return
  
  errorMsg.value = ''
  await store.runAnalysis()
  
  if (store.error) {
    showError(store.error)
  } else {
    const isReportOnly = !store.analysisResult?.predictions || store.analysisResult.predictions.length === 0
    if (isReportOnly) {
      router.push('/report-results')
    } else {
      router.push('/results')
    }
  }
}

</script>
