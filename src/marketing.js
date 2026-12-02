import { createApp } from 'vue'
import { createI18n } from 'vue-i18n'
import AOS from 'aos'
import MarketingPage from './MarketingPage.vue'
import './style.css'

import id from './locales/id.json'
import en from './locales/en.json'

const savedLocale = localStorage.getItem('syasya_lang') || 'id'
document.documentElement.lang = savedLocale

const i18n = createI18n({
  legacy: false,
  locale: savedLocale,
  fallbackLocale: 'id',
  messages: { id, en },
})

const app = createApp(MarketingPage)
app.use(i18n)
app.mount('#app')

AOS.init({
  duration: 700,
  easing: 'ease-out-cubic',
  once: true,
  offset: 60,
  delay: 0,
  anchorPlacement: 'top-bottom',
  disable: () => window.matchMedia('(prefers-reduced-motion: reduce)').matches,
})

window.addEventListener('load', () => AOS.refresh())

const observer = new MutationObserver(() => AOS.refresh())
observer.observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] })
