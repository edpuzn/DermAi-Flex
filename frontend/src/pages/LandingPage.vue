<template>
  <div class="min-h-screen bg-gradient-to-tr from-indigo-50/15 via-[#fafafc] to-purple-50/15 text-gray-900 flex flex-col font-sans relative overflow-hidden">
    
    <!-- Floating background glow elements (extremely soft for light theme) -->
    <div class="absolute top-[-10%] left-[-10%] w-[50vw] h-[50vw] bg-indigo-600/5 blur-[150px] rounded-full animate-float-slow pointer-events-none"></div>
    <div class="absolute bottom-[10%] right-[-10%] w-[40vw] h-[40vw] bg-purple-600/5 blur-[150px] rounded-full animate-float-slow pointer-events-none" style="animation-delay: 3s;"></div>
 
    <!-- Navigation -->
    <header class="bg-white/80 backdrop-blur-xl border-b border-gray-200/40 sticky top-0 z-50 transition-all duration-300">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-20 flex items-center justify-between">
        <div class="flex items-center space-x-3 group cursor-pointer">
          <div class="bg-gradient-to-br from-indigo-500 to-indigo-700 p-2.5 rounded-xl text-white shadow-[0_4px_15px_rgba(99,102,241,0.2)] group-hover:scale-105 transition-all duration-300">
            <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 3v2m6-2v2M9 19v2m6-2v2M5 9H3m2 6H3m18-6h-2m2 6h-2M7 19h10a2 2 0 002-2V7a2 2 0 00-2-2H7a2 2 0 00-2 2v10a2 2 0 002 2zM9 9h6v6H9V9z"></path>
            </svg>
          </div>
          <span class="text-xl font-extrabold text-gray-900 tracking-tight group-hover:text-indigo-600 transition-colors">{{ $t('app.title') }}</span>
        </div>
        <div class="flex items-center space-x-6">
          <div class="inline-flex items-center p-0.5 bg-gray-100 rounded-full border border-gray-200/50 shadow-inner">
            <button @click="$i18n.locale = 'tr'" :class="$i18n.locale === 'tr' ? 'bg-white text-indigo-600 shadow-sm' : 'text-gray-500 hover:text-gray-800'" class="px-3.5 py-1.5 text-xs font-bold rounded-full transition-all duration-300">TR</button>
            <button @click="$i18n.locale = 'en'" :class="$i18n.locale === 'en' ? 'bg-white text-indigo-600 shadow-sm' : 'text-gray-500 hover:text-gray-800'" class="px-3.5 py-1.5 text-xs font-bold rounded-full transition-all duration-300">EN</button>
          </div>
          <router-link to="/login" class="inline-flex items-center justify-center px-6 py-2.5 text-sm font-bold rounded-xl text-white bg-indigo-600 hover:bg-indigo-500 shadow-[0_4px_20px_rgba(99,102,241,0.25)] hover:shadow-[0_6px_25px_rgba(99,102,241,0.4)] transition-all hover:-translate-y-0.5">
            {{ $t('nav.login') }}
          </router-link>
        </div>
      </div>
    </header>
 
    <!-- Hero Section -->
    <main class="flex-1 relative z-10">
      <div class="relative pt-20 pb-36 flex content-center items-center justify-center min-h-[85vh]">
        <div class="container relative mx-auto px-4 text-center animate-fade-in-up">
          <span class="inline-flex items-center px-4 py-2 rounded-full text-xs font-bold uppercase tracking-widest bg-indigo-500/10 text-indigo-700 border border-indigo-500/20 mb-8 backdrop-blur-md">
            <span class="w-2 h-2 bg-emerald-500 rounded-full mr-2.5 animate-pulse"></span>
            {{ $t('app.online') }}
          </span>
          <h1 class="text-4xl sm:text-6xl md:text-7xl font-black tracking-tight text-indigo-950 mb-8 max-w-5xl mx-auto leading-[1.1]">
            Yapay Zeka Destekli <span class="bg-gradient-to-r from-indigo-600 via-indigo-500 to-purple-600 bg-clip-text text-transparent">Klinik Karar</span> Asistanı
          </h1>
          <p class="mt-4 text-lg sm:text-xl text-gray-500 max-w-3xl mx-auto leading-relaxed font-medium mb-14">
            {{ $t('landing.heroSubtitle') }}
          </p>
          <div class="flex flex-col sm:flex-row justify-center items-center gap-5">
            <router-link to="/login" class="w-full sm:w-auto px-8 py-4 text-base font-bold rounded-xl text-white bg-indigo-600 hover:bg-indigo-500 transition-all shadow-[0_10px_35px_rgba(99,102,241,0.3)] hover:shadow-[0_15px_40px_rgba(99,102,241,0.5)] hover:-translate-y-1 text-center">
              {{ $t('landing.getStarted') }}
            </router-link>
            <a href="#features" class="w-full sm:w-auto px-8 py-4 border border-gray-200 text-base font-bold rounded-xl text-gray-700 bg-white hover:bg-gray-50 transition-all text-center shadow-sm">
              {{ $t('landing.learnMore') }}
            </a>
          </div>
        </div>
      </div>
 
      <!-- Feature Section -->
      <div id="features" class="py-28 bg-[#fafafc]/50 border-t border-gray-200/30 relative z-15">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
            <!-- Feature 1 -->
            <div class="bg-white/80 border border-gray-200/60 p-8 rounded-2xl hover:border-indigo-500/20 hover:bg-white hover:shadow-[0_20px_40px_-15px_rgba(99,102,241,0.06)] transition-all duration-300 hover:-translate-y-1 flex flex-col items-center text-center group shadow-sm">
              <div class="w-16 h-16 bg-indigo-500/10 rounded-2xl flex items-center justify-center text-indigo-600 mb-8 group-hover:scale-110 transition-transform duration-300 shadow-[0_0_20px_rgba(99,102,241,0.05)]">
                <svg class="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19.428 15.428a2 2 0 00-1.022-.547l-2.387-.477a6 6 0 00-3.86.517l-.318.158a6 6 0 01-3.86.517L6.05 15.21a2 2 0 00-1.806.547M8 4h8l-1 1v5.172a2 2 0 00.586 1.414l5 5c1.26 1.26.367 3.414-1.415 3.414H4.828c-1.782 0-2.674-2.154-1.414-3.414l5-5A2 2 0 009 10.172V5L8 4z"></path>
                </svg>
              </div>
              <h3 class="text-xl font-extrabold text-gray-900 mb-4">{{ $t('landing.feature1Title') }}</h3>
              <p class="text-gray-500 leading-relaxed font-light text-sm">{{ $t('landing.feature1Desc') }}</p>
            </div>
            <!-- Feature 2 -->
            <div class="bg-white/80 border border-gray-200/60 p-8 rounded-2xl hover:border-purple-500/20 hover:bg-white hover:shadow-[0_20px_40px_-15px_rgba(168,85,247,0.06)] transition-all duration-300 hover:-translate-y-1 flex flex-col items-center text-center group shadow-sm">
              <div class="w-16 h-16 bg-purple-500/10 rounded-2xl flex items-center justify-center text-purple-600 mb-8 group-hover:scale-110 transition-transform duration-300 shadow-[0_0_20px_rgba(168,85,247,0.05)]">
                <svg class="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path>
                </svg>
              </div>
              <h3 class="text-xl font-extrabold text-gray-900 mb-4">{{ $t('landing.feature2Title') }}</h3>
              <p class="text-gray-500 leading-relaxed font-light text-sm">{{ $t('landing.feature2Desc') }}</p>
            </div>
            <!-- Feature 3 -->
            <div class="bg-white/80 border border-gray-200/60 p-8 rounded-2xl hover:border-blue-500/20 hover:bg-white hover:shadow-[0_20px_40px_-15px_rgba(59,130,246,0.06)] transition-all duration-300 hover:-translate-y-1 flex flex-col items-center text-center group shadow-sm">
              <div class="w-16 h-16 bg-blue-500/10 rounded-2xl flex items-center justify-center text-blue-600 mb-8 group-hover:scale-110 transition-transform duration-300 shadow-[0_0_20px_rgba(59,130,246,0.05)]">
                <svg class="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z"></path>
                </svg>
              </div>
              <h3 class="text-xl font-extrabold text-gray-900 mb-4">{{ $t('landing.feature3Title') }}</h3>
              <p class="text-gray-500 leading-relaxed font-light text-sm">{{ $t('landing.feature3Desc') }}</p>
            </div>
          </div>
        </div>
      </div>
    </main>
 
    <!-- Footer -->
    <footer class="bg-white py-14 border-t border-gray-200/50 text-center relative z-10">
      <p class="text-sm font-semibold text-gray-400">{{ $t('landing.footer') }}</p>
      <p class="text-xs text-gray-400 mt-3">{{ $t('app.version') }}</p>
    </footer>
  </div>
</template>
 
<script setup>
</script>
 
<style scoped>
@keyframes float-slow {
  0%, 100% { transform: translateY(0) scale(1); }
  50% { transform: translateY(-25px) scale(1.03); }
}
.animate-float-slow {
  animation: float-slow 8s ease-in-out infinite;
}
</style>
