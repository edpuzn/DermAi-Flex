<template>
  <div class="fixed bottom-6 left-4 right-4 md:left-6 md:right-6 max-w-5xl mx-auto bg-white/75 backdrop-blur-xl border border-gray-200/60 rounded-2xl shadow-[0_20px_40px_rgba(0,0,0,0.08)] z-20 transition-all duration-300 transform translate-y-0 hover:shadow-[0_25px_50px_rgba(0,0,0,0.12)]">
    <div class="px-6 py-4 flex items-center justify-between">
      <div class="flex items-center space-x-3">
        <div class="w-2 h-2 rounded-full" :class="isAnalyzing ? 'bg-indigo-600 animate-ping' : (isValid ? 'bg-green-500 animate-pulse' : 'bg-gray-300')"></div>
        <span class="text-xs font-bold uppercase tracking-wider" :class="isAnalyzing ? 'text-indigo-600 animate-pulse' : (isValid ? 'text-gray-700' : 'text-gray-400')">
          <template v-if="isAnalyzing">{{ $t('action.processing') }}</template>
          <template v-else-if="isValid">{{ $t('action.ready') }}</template>
          <template v-else>{{ $t('action.uploadReq') }}</template>
        </span>
      </div>
      
      <button 
        @click="$emit('analyze')"
        :disabled="!isValid || isAnalyzing"
        class="relative inline-flex items-center px-6 py-3 border border-transparent text-xs font-black uppercase tracking-widest rounded-xl text-white transition-all duration-300 focus:outline-none transform active:scale-95 shadow-md"
        :class="[
          isValid && !isAnalyzing ? 'bg-indigo-600 hover:bg-indigo-500 hover:shadow-[0_8px_25px_rgba(99,102,241,0.4)] hover:-translate-y-0.5' : 'bg-gray-200 text-gray-400 cursor-not-allowed shadow-none',
          isAnalyzing ? 'bg-indigo-500 overflow-hidden' : ''
        ]"
      >
        <!-- Shimmer line for analyzing state -->
        <div v-if="isAnalyzing" class="absolute inset-0 w-full h-full bg-gradient-to-r from-transparent via-white/25 to-transparent animate-pulse" style="transform: skewX(-20deg)"></div>
        
        <svg v-if="isAnalyzing" class="animate-spin -ml-1 mr-2 h-4 w-4 text-white" fill="none" viewBox="0 0 24 24">
          <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
          <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
        </svg>
        <svg v-else class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"></path></svg>
        {{ isAnalyzing ? $t('action.analyzingBtn') : $t('action.analyzeBtn') }}
      </button>
    </div>
  </div>
</template>

<script setup>
defineProps({
  isValid: Boolean,
  isAnalyzing: Boolean
})
defineEmits(['analyze'])
</script>
