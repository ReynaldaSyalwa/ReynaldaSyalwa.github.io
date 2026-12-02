<script setup>
/**
 * Hasil Kinerja — Digital Marketing.
 *
 * Tiga blok yang dulu terpisah di halaman home (Brand, Hasil, Iklan) sekarang
 * dikumpulkan di sini, ditutup dengan galeri flyer & video sebagai bahan
 * kampanyenya. Filter periode tunggal (PERIOD) menggerakkan Growth dan Ads
 * sekaligus, jadi angka di kedua blok selalu konsisten.
 */
import { ref } from 'vue'
import { useI18n } from 'vue-i18n'
import { Palette, Megaphone, ArrowUpRight } from 'lucide-vue-next'
import BrandSection from './components/BrandSection.vue'
import GrowthSection from './components/GrowthSection.vue'
import AdsSection from './components/AdsSection.vue'
import { FLYERS, VIDEOS } from './composables/usePortfolio'

const { t, locale } = useI18n()

const zoom = ref(null)
const flyerUrl = f => `/media/flyers/${f}.webp`
const posterUrl = f => `/media/posters/${f}.webp`

const flyerCount = FLYERS.length
const videoCount = VIDEOS.length
</script>

<template>
  <main class="bg-cream">
    <!-- Kepala halaman -->
    <section class="px-5 pt-10 pb-4 sm:px-8 sm:pt-14">
      <div class="mx-auto max-w-shell">
        <a
          href="./index.html"
          class="inline-flex items-center gap-1.5 text-[11px] font-semibold uppercase tracking-wide2 text-ink/45 transition-colors hover:text-ink"
        >
          ← {{ t('mk_page.back') }}
        </a>

        <p class="mt-6 text-[10.5px] font-bold uppercase tracking-wide2 text-amber-deep">
          {{ t('mk_page.eyebrow') }}
        </p>
        <h1 class="mt-2 max-w-3xl font-display text-display-sm font-extrabold text-ink">
          {{ t('mk_page.title') }}
        </h1>
        <p class="mt-3 max-w-2xl text-[14.5px] leading-relaxed text-ink/60">
          {{ t('mk_page.lead') }}
        </p>

        <!-- Daftar isi halaman -->
        <nav class="mt-6 flex flex-wrap gap-2">
          <a
            href="#brand"
            class="rounded-pill border border-ink/12 bg-white px-3.5 py-1.5 text-[11.5px] font-semibold text-ink/65 transition-colors hover:border-ink/35 hover:text-ink"
          >01 · {{ t('brand.title_part1') }} {{ t('brand.title_part2') }}</a>
          <a
            href="#growth"
            class="rounded-pill border border-ink/12 bg-white px-3.5 py-1.5 text-[11.5px] font-semibold text-ink/65 transition-colors hover:border-ink/35 hover:text-ink"
          >02 · {{ t('growth.title_part1') }} {{ t('growth.title_part2') }}</a>
          <a
            href="#ads"
            class="rounded-pill border border-ink/12 bg-white px-3.5 py-1.5 text-[11.5px] font-semibold text-ink/65 transition-colors hover:border-ink/35 hover:text-ink"
          >03 · {{ t('ads.title_part1') }} {{ t('ads.title_part2') }}</a>
          <a
            href="#flyer"
            class="rounded-pill border border-ink/12 bg-white px-3.5 py-1.5 text-[11.5px] font-semibold text-ink/65 transition-colors hover:border-ink/35 hover:text-ink"
          >04 · {{ t('mk_page.flyer_title') }}</a>
          <a
            href="#video"
            class="rounded-pill border border-ink/12 bg-white px-3.5 py-1.5 text-[11.5px] font-semibold text-ink/65 transition-colors hover:border-ink/35 hover:text-ink"
          >05 · {{ t('mk_page.video_title') }}</a>
        </nav>
      </div>
    </section>

    <!-- 01 Brand · 02 Hasil · 03 Iklan -->
    <BrandSection />
    <GrowthSection />
    <AdsSection />

    <!-- 04 Flyer -->
    <section id="flyer" class="px-5 pb-10 sm:px-8">
      <div class="mx-auto max-w-shell">
        <h2 class="flex items-center gap-2 font-display text-lg font-extrabold text-ink">
          <Palette class="h-4 w-4 text-amber-deep" />
          {{ t('mk_page.flyer_title') }}
          <span class="rounded-pill bg-ink/5 px-2 py-0.5 font-mono text-[10px] text-ink/45">{{ flyerCount }}</span>
        </h2>
        <p class="mt-2 max-w-2xl text-[13px] leading-relaxed text-ink/55">{{ t('mk_page.flyer_desc') }}</p>

        <div class="mt-4 grid grid-cols-2 gap-3 sm:grid-cols-3 lg:grid-cols-4">
          <figure
            v-for="f in FLYERS"
            :key="f.file"
            class="group cursor-zoom-in overflow-hidden rounded-card border border-ink/8 bg-white shadow-soft transition-shadow hover:shadow-lift"
            @click="zoom = { kind: 'flyer', item: f }"
          >
            <img
              :src="flyerUrl(f.file)"
              :alt="locale === 'id' ? f.title_id : f.title_en"
              class="aspect-[4/5] w-full object-cover"
              loading="lazy"
              decoding="async"
            />
            <figcaption class="border-t border-ink/8 px-3 py-2.5">
              <p class="text-[11.5px] font-semibold leading-snug text-ink">{{ locale === 'id' ? f.title_id : f.title_en }}</p>
              <p class="mt-0.5 text-[9.5px] uppercase tracking-wide2" :class="f.brand === 'iso' ? 'text-amber-deep' : 'text-sage'">
                {{ f.brand === 'iso' ? 'Sertifikasi ISO' : 'IWASH Cleaning' }}
              </p>
            </figcaption>
          </figure>
        </div>
      </div>
    </section>

    <!-- 05 Video -->
    <section id="video" class="px-5 pb-10 sm:px-8">
      <div class="mx-auto max-w-shell">
        <h2 class="flex items-center gap-2 font-display text-lg font-extrabold text-ink">
          <Megaphone class="h-4 w-4 text-amber-deep" />
          {{ t('mk_page.video_title') }}
          <span class="rounded-pill bg-ink/5 px-2 py-0.5 font-mono text-[10px] text-ink/45">{{ videoCount }}</span>
        </h2>
        <p class="mt-2 max-w-2xl text-[13px] leading-relaxed text-ink/55">{{ t('mk_page.video_desc') }}</p>

        <div class="mt-4 grid grid-cols-2 gap-3 sm:grid-cols-3 lg:grid-cols-4">
          <figure
            v-for="v in VIDEOS"
            :key="v.file"
            class="group cursor-zoom-in overflow-hidden rounded-card border border-ink/8 bg-white shadow-soft transition-shadow hover:shadow-lift"
            @click="zoom = { kind: 'video', item: v }"
          >
            <div class="relative aspect-[4/5] bg-ink/5">
              <img
                :src="posterUrl(v.poster)"
                :alt="locale === 'id' ? v.title_id : v.title_en"
                class="h-full w-full object-cover"
                loading="lazy"
                decoding="async"
              />
              <span
                v-if="v.duration"
                class="absolute right-2 top-2 rounded bg-ink/80 px-1.5 py-0.5 font-mono text-[9.5px] text-white"
              >{{ v.duration }}</span>
            </div>
            <figcaption class="border-t border-ink/8 px-3 py-2.5">
              <p class="text-[11.5px] font-semibold leading-snug text-ink">{{ locale === 'id' ? v.title_id : v.title_en }}</p>
            </figcaption>
          </figure>
        </div>
      </div>
    </section>

    <!-- CTA ke divisi lain -->
    <section class="px-5 pb-16 sm:px-8 sm:pb-24">
      <div class="mx-auto max-w-shell">
        <div class="rounded-card bg-ink p-7 shadow-lift sm:p-9">
          <h2 class="font-display text-xl font-extrabold text-white sm:text-2xl">
            {{ t('mk_page.cta_title') }}
          </h2>
          <p class="mt-2 max-w-xl text-[13.5px] leading-relaxed text-white/60">
            {{ t('mk_page.cta_desc') }}
          </p>
          <div class="mt-5 flex flex-wrap gap-2.5">
            <a
              href="./teknikal-admin.html"
              class="inline-flex items-center gap-1.5 rounded-pill bg-amber px-5 py-2.5 text-[12.5px] font-bold text-ink transition-opacity hover:opacity-90"
            >
              {{ t('mk_page.cta_admin') }}
              <ArrowUpRight class="h-3.5 w-3.5" />
            </a>
            <a
              href="./index.html#contact"
              class="inline-flex items-center gap-1.5 rounded-pill border border-white/25 px-5 py-2.5 text-[12.5px] font-bold text-white transition-colors hover:bg-white/10"
            >
              {{ t('mk_page.cta_contact') }}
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
            <p class="text-[13px] font-bold text-ink">
              {{ locale === 'id'
                ? (zoom.item.title_id || zoom.item.moment_id || '')
                : (zoom.item.title_en || zoom.item.moment_id || '') }}
            </p>
            <button
              type="button"
              class="rounded-pill bg-ink/5 px-3 py-1.5 text-[11.5px] font-bold text-ink/60 hover:bg-ink/10 hover:text-ink"
              @click="zoom = null"
            >{{ t('common.close') }}</button>
          </div>

          <div class="max-h-[78vh] overflow-auto bg-cream p-3">
            <img
              v-if="zoom.kind === 'flyer'"
              :src="flyerUrl(zoom.item.file)"
              alt=""
              class="mx-auto max-h-[72vh] w-auto rounded-card"
            />
            <video
              v-else
              :src="`/media/video/${zoom.item.file}.mp4`"
              :poster="posterUrl(zoom.item.poster)"
              controls
              autoplay
              playsinline
              class="mx-auto max-h-[72vh] w-auto rounded-card"
            />
          </div>
        </div>
      </div>
    </Teleport>
  </main>
</template>
