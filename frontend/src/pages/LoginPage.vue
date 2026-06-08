<template>
  <div class="min-h-screen bg-gradient-to-tr from-indigo-50/15 via-[#fafafc] to-purple-50/15 flex flex-col justify-center py-12 sm:px-6 lg:px-8 font-sans relative overflow-hidden">
    
    <!-- Premium Mesh Gradient Background (soft blobs for light mode) -->
    <div class="absolute inset-0 z-0">
      <div class="absolute top-[-10%] left-[-10%] w-[40%] h-[40%] bg-indigo-600/5 blur-[120px] rounded-full animate-pulse"></div>
      <div class="absolute bottom-[-10%] right-[-10%] w-[40%] h-[40%] bg-purple-600/5 blur-[120px] rounded-full"></div>
    </div>

    <div class="sm:mx-auto sm:w-full sm:max-w-md relative z-10">
      <div class="flex justify-center mb-6">
        <div class="bg-gradient-to-br from-indigo-500 to-indigo-700 p-4 rounded-3xl text-white shadow-[0_4px_20px_rgba(99,102,241,0.25)] transform hover:scale-110 transition-all duration-500 cursor-pointer">
          <svg class="w-12 h-12" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M9 3v2m6-2v2M9 19v2m6-2v2M5 9H3m2 6H3m18-6h-2m2 6h-2M7 19h10a2 2 0 002-2V7a2 2 0 00-2-2H7a2 2 0 00-2 2v10a2 2 0 002 2zM9 9h6v6H9V9z"></path>
          </svg>
        </div>
      </div>
      <h2 class="text-center text-4xl font-black text-indigo-950 tracking-tight drop-shadow-sm">
        {{ isLoginMode ? $t('login.title') : 'DermAI Kayıt' }}
      </h2>
      <p class="mt-3 text-center text-sm text-gray-500 font-medium">
        {{ isLoginMode ? $t('login.subtitle') : 'Yeni bir hekim veya araştırmacı hesabı oluşturun' }}
      </p>
    </div>

    <div class="mt-10 sm:mx-auto sm:w-full sm:max-w-md px-4 sm:px-0 relative z-10">
      <!-- Glassmorphism Card -->
      <div class="bg-white/80 backdrop-blur-2xl py-10 px-8 shadow-[0_20px_50px_rgba(99,102,241,0.05)] rounded-[2.5rem] border border-gray-200/60 sm:px-12 transition-all hover:border-indigo-150">
        
        <form class="space-y-7" @submit.prevent="handleLogin">
          <!-- Hekim Ad Soyad (Signup Mode Only) -->
          <div v-if="!isLoginMode">
            <label for="fullname" class="block text-[10px] font-black text-indigo-600 uppercase tracking-[0.2em] mb-2 ml-1">
              Hekim Adı Soyadı
            </label>
            <div class="relative group">
              <input 
                id="fullname" 
                v-model="fullName" 
                type="text" 
                required 
                class="block w-full px-5 py-4 bg-gray-50 border border-gray-200 rounded-2xl text-gray-900 placeholder-gray-400 focus:outline-none focus:bg-white focus:ring-2 focus:ring-indigo-500/20 focus:border-indigo-600 transition-all hover:bg-gray-100/70 shadow-sm"
                placeholder="Dr. Mustafa Yılmaz"
              />
              <div class="absolute inset-y-0 right-0 pr-4 flex items-center pointer-events-none text-gray-400 group-focus-within:text-indigo-600 transition-colors">
                <svg class="h-5 w-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M16 7a4 4 0 11-8 0 4 4 0 018 0zM12 14a7 7 0 00-7 7h14a7 7 0 00-7-7z"></path></svg>
              </div>
            </div>
          </div>

          <!-- Kurum E-postası (Login & Signup Mode) -->
          <div>
            <label for="username" class="block text-[10px] font-black text-indigo-600 uppercase tracking-[0.2em] mb-2 ml-1">
              {{ isLoginMode ? 'Kullanıcı Adı veya E-posta' : 'Kurum E-postası' }}
            </label>
            <div class="relative group">
              <input 
                id="username" 
                v-model="username" 
                type="text" 
                required 
                class="block w-full px-5 py-4 bg-gray-50 border border-gray-200 rounded-2xl text-gray-900 placeholder-gray-400 focus:outline-none focus:bg-white focus:ring-2 focus:ring-indigo-500/20 focus:border-indigo-600 transition-all hover:bg-gray-100/70 shadow-sm"
                :placeholder="isLoginMode ? 'admin' : 'hekim@hastane.gov.tr'"
              />
              <div class="absolute inset-y-0 right-0 pr-4 flex items-center pointer-events-none text-gray-400 group-focus-within:text-indigo-600 transition-colors">
                <svg class="h-5 w-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 8l7.89 5.26a2 2 0 002.22 0L21 8M5 19h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"></path>
                </svg>
              </div>
            </div>
          </div>

          <!-- Diploma Tescil No (Signup Mode Only) -->
          <div v-if="!isLoginMode">
            <label for="licenseNo" class="block text-[10px] font-black text-indigo-600 uppercase tracking-[0.2em] mb-2 ml-1">
              Diploma Tescil / Uzmanlık No
            </label>
            <div class="relative group">
              <input 
                id="licenseNo" 
                v-model="licenseNo" 
                type="text" 
                required 
                class="block w-full px-5 py-4 bg-gray-50 border border-gray-200 rounded-2xl text-gray-900 placeholder-gray-400 focus:outline-none focus:bg-white focus:ring-2 focus:ring-indigo-500/20 focus:border-indigo-600 transition-all hover:bg-gray-100/70 shadow-sm"
                placeholder="165432"
              />
              <div class="absolute inset-y-0 right-0 pr-4 flex items-center pointer-events-none text-gray-400 group-focus-within:text-indigo-600 transition-colors">
                <svg class="h-5 w-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.2" d="M9 12l2 2 4-4m5.618-4.016A11.955 11.955 0 0112 2.944a11.955 11.955 0 01-8.618 3.04A12.02 12.02 0 003 9c0 5.591 3.824 10.29 9 11.622 5.176-1.332 9-6.03 9-11.622 0-1.042-.133-2.052-.382-3.016z"></path></svg>
              </div>
            </div>
          </div>

          <!-- Çalıştığı Klinik / Hastane (Signup Mode Only) -->
          <div v-if="!isLoginMode">
            <label for="institution" class="block text-[10px] font-black text-indigo-600 uppercase tracking-[0.2em] mb-2 ml-1">
              Kurum / Hastane Bilgisi
            </label>
            <div class="relative group">
              <input 
                id="institution" 
                v-model="institution" 
                type="text" 
                required 
                class="block w-full px-5 py-4 bg-gray-50 border border-gray-200 rounded-2xl text-gray-900 placeholder-gray-400 focus:outline-none focus:bg-white focus:ring-2 focus:ring-indigo-500/20 focus:border-indigo-600 transition-all hover:bg-gray-100/70 shadow-sm"
                placeholder="İstanbul Çam ve Sakura Hastanesi"
              />
              <div class="absolute inset-y-0 right-0 pr-4 flex items-center pointer-events-none text-gray-400 group-focus-within:text-indigo-600 transition-colors">
                <svg class="h-5 w-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4"></path></svg>
              </div>
            </div>
          </div>

          <!-- Şifre (Login & Signup Mode) -->
          <div>
            <label for="password" class="block text-[10px] font-black text-indigo-600 uppercase tracking-[0.2em] mb-2 ml-1">
              Şifre
            </label>
            <div class="relative group">
              <input 
                id="password" 
                v-model="password" 
                type="password" 
                required 
                class="block w-full px-5 py-4 bg-gray-50 border border-gray-200 rounded-2xl text-gray-900 placeholder-gray-400 focus:outline-none focus:bg-white focus:ring-2 focus:ring-indigo-500/20 focus:border-indigo-600 transition-all hover:bg-gray-100/70 shadow-sm"
                placeholder="••••••••"
              />
              <div class="absolute inset-y-0 right-0 pr-4 flex items-center pointer-events-none text-gray-400 group-focus-within:text-indigo-600 transition-colors">
                <svg class="h-5 w-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 00-2 2zm10-10V7a4 4 0 00-8 0v4h8z"></path></svg>
              </div>
            </div>
          </div>

          <div v-if="auth.error" class="bg-red-500/10 border border-red-500/20 text-red-600 px-5 py-4 rounded-2xl text-xs font-bold flex items-center gap-3 animate-shake">
            <svg class="w-5 h-5 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
            {{ $t('login.error') }}
          </div>

          <div class="pt-2">
            <button 
              type="submit" 
              :disabled="auth.isLoading"
              class="w-full relative group overflow-hidden py-4 px-4 rounded-2xl bg-indigo-600 text-sm font-black text-white shadow-[0_10px_30px_rgba(79,70,229,0.3)] hover:shadow-[0_15px_40px_rgba(79,70,229,0.5)] transition-all duration-300 transform active:scale-[0.98] disabled:opacity-50"
            >
              <div class="absolute inset-0 bg-gradient-to-r from-indigo-500 to-purple-600 opacity-0 group-hover:opacity-100 transition-opacity duration-500"></div>
              <span class="relative z-10 flex justify-center items-center">
                <template v-if="auth.isLoading">
                  <svg class="animate-spin -ml-1 mr-3 h-5 w-5 text-white" fill="none" viewBox="0 0 24 24">
                    <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                    <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                  </svg>
                  {{ $t('login.processing') }}
                </template>
                <template v-else>{{ isLoginMode ? $t('login.submit') : 'KAYIT OL VE GİRİŞ YAP' }}</template>
              </span>
            </button>
          </div>
          
          <div class="text-center mt-6">
            <button type="button" @click="isLoginMode = !isLoginMode" class="text-xs text-indigo-600 hover:text-indigo-700 font-bold uppercase tracking-wider underline transition-colors focus:outline-none">
              {{ isLoginMode ? 'Hesabınız yok mu? Yeni Hesap Oluşturun' : 'Zaten hesabınız var mı? Giriş Yapın' }}
            </button>
          </div>
        </form>
      </div>
      
      <p class="mt-10 text-center text-[10px] text-gray-400 font-bold uppercase tracking-[0.2em]">
        &copy; 2026 DermAI Laboratory. {{ $t('app.version') }}
      </p>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const router = useRouter()
const auth = useAuthStore()

const isLoginMode = ref(true)
const username = ref('')
const password = ref('')

// Clinical registration fields
const fullName = ref('')
const licenseNo = ref('')
const institution = ref('')

const handleLogin = async () => {
  let success = false
  if (isLoginMode.value) {
    success = await auth.login(username.value, password.value)
  } else {
    success = await auth.register(username.value, password.value)
  }
  
  if (success) {
    router.push('/')
  }
}
</script>

<style scoped>
.animate-shake {
  animation: shake 0.5s cubic-bezier(.36,.07,.19,.97) both;
}

@keyframes shake {
  10%, 90% { transform: translate3d(-1px, 0, 0); }
  20%, 80% { transform: translate3d(2px, 0, 0); }
  30%, 50%, 70% { transform: translate3d(-4px, 0, 0); }
  40%, 60% { transform: translate3d(4px, 0, 0); }
}

input::placeholder {
  color: rgba(107, 114, 128, 0.5);
}
</style>
