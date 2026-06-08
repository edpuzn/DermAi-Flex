<template>
  <div class="relative min-h-screen">
    <!-- Language Switch Loader Overlay -->
    <transition name="fade-overlay">
      <div v-if="isLangChanging" class="fixed inset-0 z-[100] flex flex-col items-center justify-center bg-white/95 backdrop-blur-md">
        <div class="relative w-16 h-16 mb-5">
          <div class="absolute inset-0 border-4 border-indigo-100 rounded-full"></div>
          <div class="absolute inset-0 border-4 border-indigo-600 rounded-full border-t-transparent animate-spin"></div>
        </div>
        <p class="text-xs font-black text-gray-800 uppercase tracking-[0.25em] animate-pulse">
          {{ locale === 'tr' ? 'Sistem Dili Ayarlanıyor...' : 'Adjusting System Language...' }}
        </p>
      </div>
    </transition>

    <router-view v-slot="{ Component }">
      <transition name="fade-page" mode="out-in">
        <component :is="Component" />
      </transition>
    </router-view>
  </div>
</template>

<script setup>
import { ref, watch } from 'vue'
import { useI18n } from 'vue-i18n'

const { locale } = useI18n()
const isLangChanging = ref(false)

watch(locale, () => {
  isLangChanging.value = true
  setTimeout(() => {
    isLangChanging.value = false
  }, 450)
})
</script>

<style>
/* Modern smooth page transitions */
.fade-page-enter-active,
.fade-page-leave-active {
  transition: opacity 0.3s cubic-bezier(0.4, 0, 0.2, 1), transform 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.fade-page-enter-from {
  opacity: 0;
  transform: translateY(8px);
}

.fade-page-leave-to {
  opacity: 0;
  transform: translateY(-8px);
}

/* Fade transition for language overlay */
.fade-overlay-enter-active,
.fade-overlay-leave-active {
  transition: opacity 0.25s ease;
}

.fade-overlay-enter-from,
.fade-overlay-leave-to {
  opacity: 0;
}
</style>
