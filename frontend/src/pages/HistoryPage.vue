<template>
  <div class="min-h-screen bg-gradient-to-tr from-indigo-50/15 via-[#fafafc] to-purple-50/15 text-gray-900 font-sans pb-32">
    <!-- Header -->
    <header class="bg-white/80 backdrop-blur-xl border-b border-gray-250/30 sticky top-0 z-40 shadow-[0_4px_20px_-5px_rgba(0,0,0,0.015)]">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4 flex items-center justify-between">
        <router-link to="/dashboard" class="flex items-center px-4 py-2 bg-gray-50 border border-gray-200/60 rounded-xl text-xs font-bold text-gray-600 hover:text-indigo-600 hover:bg-indigo-50/50 hover:border-indigo-100 hover:-translate-y-0.5 transition-all duration-300">
          <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.2" d="M10 19l-7-7m0 0l7-7m-7 7h18"></path></svg>
          <span>{{ $t('nav.backToDashboard') }}</span>
        </router-link>
        <h1 class="text-sm font-black uppercase tracking-wider text-gray-900">Analiz Arşiv Kayıtları</h1>
        <div class="w-28"></div> <!-- Spacer -->
      </div>
    </header>

    <main class="max-w-3xl mx-auto px-4 sm:px-6 py-12 animate-fade-in-up">
      <div v-if="store.history.length > 0" class="space-y-4">
        <div v-for="item in store.history" :key="item.id" class="bg-white rounded-2xl shadow-[0_4px_25px_-5px_rgba(0,0,0,0.02)] border border-gray-200/50 p-5 hover:shadow-[0_12px_35px_rgba(99,102,241,0.06)] hover:border-indigo-200/60 hover:-translate-y-0.5 transition-all duration-300 cursor-pointer" @click="viewResult(item)">
          <div class="flex items-center justify-between">
            <div class="flex items-center space-x-4">
              <div class="w-12 h-12 bg-indigo-50/70 border border-indigo-100/50 rounded-xl flex items-center justify-center text-indigo-600">
                <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.8" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path></svg>
              </div>
              <div>
                <h3 class="font-extrabold text-sm text-gray-900">Analiz Protokolü #{{ item.id.toString().slice(-6) }}</h3>
                <p class="text-xs text-gray-400 mt-1 font-medium">{{ new Date(item.timestamp).toLocaleString('tr-TR') }}</p>
              </div>
            </div>
            <div class="text-right">
              <span class="inline-flex items-center px-3.5 py-1.5 rounded-full text-xs font-bold bg-indigo-50 text-indigo-700 border border-indigo-100/50 shadow-sm">
                {{ item.result.predictions[0]?.class || 'Klinik Rapor' }}
              </span>
            </div>
          </div>
        </div>
      </div>
      
      <div v-else class="text-center py-20 bg-white border border-gray-200/50 rounded-3xl shadow-[0_4px_25px_-5px_rgba(0,0,0,0.02)]">
        <div class="w-16 h-16 bg-gray-50 border border-gray-100 rounded-2xl flex items-center justify-center mx-auto mb-6 text-gray-400">
          <svg class="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.8" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
        </div>
        <h3 class="text-base font-black uppercase tracking-wider text-gray-900">Geçmiş Kayıt Bulunamadı</h3>
        <p class="text-sm text-gray-500 mt-2 font-medium max-w-sm mx-auto">Sistemde henüz yapılmış bir analiz bulunmuyor. Yeni bir analiz başlatarak başlayabilirsiniz.</p>
        <router-link to="/dashboard" class="mt-8 inline-block bg-indigo-600 text-white px-6 py-3 rounded-xl text-xs font-bold uppercase tracking-wider hover:bg-indigo-500 transition-all shadow-md shadow-indigo-100 hover:shadow-lg hover:shadow-indigo-200">Yeni Analiz Başlat</router-link>
      </div>
    </main>
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAnalysisStore } from '../stores/analysis'

const store = useAnalysisStore()
const router = useRouter()

onMounted(async () => {
  await store.fetchHistory()
})

const viewResult = (item) => {
  store.analysisResult = item.result
  const isReportOnly = !item.result?.predictions || item.result.predictions.length === 0
  if (isReportOnly) {
    router.push('/report-results')
  } else {
    router.push('/results')
  }
}
</script>
