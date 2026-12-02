<script setup>
/**
 * Halaman Teknikal Admin — dipisah total dari halaman digital marketing.
 * Berisi bukti kerja administrasi sertifikasi: rekap ads, evaluasi bulanan,
 * log request sertifikat, dan log sertifikat training.
 */
import { ref } from 'vue'
import { useI18n } from 'vue-i18n'
import {
  FileSpreadsheet, ClipboardList, BadgeCheck, Wallet, ArrowUpRight,
} from 'lucide-vue-next'

const { t, locale } = useI18n()

const zoom = ref(null)
const url = f => `/media/admin/${f}.webp`

const docs = [
  { key: 'rekap', file: 'admin_01_rekap_ads_pipeline', icon: ClipboardList },
  { key: 'rekap2', file: 'admin_02_rekap_ads_bulanan', icon: ClipboardList },
  { key: 'evaluasi', file: 'admin_03_evaluasi_nov2026', icon: Wallet },
  { key: 'request', file: 'admin_04_log_request', icon: FileSpreadsheet },
  { key: 'sertifikat', file: 'admin_05_log_sertifikat_training', icon: BadgeCheck },
]
</script>

<template>
  <main class="bg-cream">
    <!-- Hero -->
    <section class="px-5 pt-10 pb-6 sm:px-8 sm:pt-14">
      <div class="mx-auto max-w-shell">
        <a
          href="./index.html"
          class="inline-flex items-center gap-1.5 text-[11px] font-semibold uppercase tracking-wide2 text-ink/45 transition-colors hover:text-ink"
        >
          ← {{ t('admin_page.back') }}
        </a>

        <p class="mt-6 text-[10.5px] font-bold uppercase tracking-wide2 text-amber-deep">
          {{ t('admin_page.eyebrow') }}
        </p>
        <h1 class="mt-2 font-display text-display-sm font-extrabold text-ink">
          {{ t('admin_page.title') }}
        </h1>
        <p class="mt-3 max-w-2xl text-[14.5px] leading-relaxed text-ink/60">
          {{ t('admin_page.lead') }}
        </p>
      </div>
    </section>

    <!-- Alur kerja -->
    <section class="px-5 pb-4 sm:px-8">
      <div class="mx-auto max-w-shell">
        <div class="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
          <div
            v-for="(s, i) in 6"
            :key="s"
            class="rounded-card border border-ink/8 bg-white p-5 shadow-soft"
          >
            <span class="font-mono text-[11px] font-bold text-amber-deep">
              {{ String(s).padStart(2, '0') }}
            </span>
            <p class="mt-2 text-[13px] leading-relaxed text-ink/70">
              {{ t(`roles.tech_steps[${i}]`) }}
            </p>
          </div>
        </div>
      </div>
    </section>

    <!-- Bukti dokumen -->
    <section class="px-5 py-10 sm:px-8 sm:py-14">
      <div class="mx-auto max-w-shell">
        <h2 class="font-display text-lg font-extrabold text-ink">
          {{ t('admin_page.docs_title') }}
        </h2>
        <p class="mt-2 max-w-2xl text-[13.5px] leading-relaxed text-ink/55">
          {{ t('admin_page.docs_desc') }}
        </p>

        <div class="mt-6 space-y-4">
          <figure
            v-for="d in docs"
            :key="d.file"
            class="group cursor-zoom-in overflow-hidden rounded-card border border-ink/8 bg-white shadow-soft transition-shadow hover:shadow-lift"
            @click="zoom = d"
          >
            <div class="flex items-center justify-between gap-3 border-b border-ink/8 px-4 py-3">
              <div class="flex items-center gap-2">
                <component :is="d.icon" class="h-4 w-4 text-amber-deep" />
                <p class="text-[12.5px] font-bold text-ink">{{ t(`admin_page.d_${d.key}`) }}</p>
              </div>
              <span class="rounded-pill bg-amber/12 px-2.5 py-1 text-[9px] font-bold uppercase tracking-wide2 text-amber-deep">
                {{ t('admin_page.zoom') }}
              </span>
            </div>
            <div class="bg-[#fbfbf9] p-2 sm:p-3">
              <img
                :src="url(d.file)"
                :alt="t(`admin_page.d_${d.key}`)"
                class="w-full rounded-[10px] border border-ink/6"
                loading="lazy"
                decoding="async"
              />
            </div>
            <figcaption class="border-t border-ink/8 px-4 py-3 text-[11.5px] leading-relaxed text-ink/50">
              {{ t(`admin_page.n_${d.key}`) }}
            </figcaption>
          </figure>
        </div>
      </div>
    </section>

    <!-- CTA balik -->
    <section class="px-5 pb-16 sm:px-8 sm:pb-24">
      <div class="mx-auto max-w-shell">
        <div class="rounded-card bg-ink p-7 shadow-lift sm:p-9">
          <h2 class="font-display text-xl font-extrabold text-white sm:text-2xl">
            {{ t('admin_page.cta_title') }}
          </h2>
          <p class="mt-2 max-w-xl text-[13.5px] leading-relaxed text-white/60">
            {{ t('admin_page.cta_desc') }}
          </p>
          <div class="mt-5 flex flex-wrap gap-2.5">
            <a
              href="./digital-marketing.html"
              class="inline-flex items-center gap-1.5 rounded-pill bg-amber px-5 py-2.5 text-[12.5px] font-bold text-ink transition-opacity hover:opacity-90"
            >
              {{ t('admin_page.cta_marketing') }}
              <ArrowUpRight class="h-3.5 w-3.5" />
            </a>
            <a
              href="./index.html#contact"
              class="inline-flex items-center gap-1.5 rounded-pill border border-white/25 px-5 py-2.5 text-[12.5px] font-bold text-white transition-colors hover:bg-white/10"
            >
              {{ t('admin_page.cta_contact') }}
            </a>
          </div>
        </div>
      </div>
    </section>

    <!-- Lightbox -->
    <Teleport to="body">
      <div
        v-if="zoom"
        class="fixed inset-0 z-[80] flex items-center justify-center bg-ink/85 p-4 backdrop-blur-sm"
        @click.self="zoom = null"
      >
        <div class="max-h-full w-full max-w-6xl overflow-hidden rounded-card bg-white shadow-lift">
          <div class="flex items-center justify-between gap-4 border-b border-ink/8 px-5 py-3">
            <p class="text-[13px] font-bold text-ink">{{ t(`admin_page.d_${zoom.key}`) }}</p>
            <button
              type="button"
              class="rounded-pill bg-ink/5 px-3 py-1.5 text-[11.5px] font-bold text-ink/60 hover:bg-ink/10 hover:text-ink"
              @click="zoom = null"
            >{{ t('common.close') }}</button>
          </div>
          <div class="max-h-[78vh] overflow-auto bg-cream p-3">
            <img :src="url(zoom.file)" alt="" class="w-full rounded-card" />
          </div>
        </div>
      </div>
    </Teleport>
  </main>
</template>
