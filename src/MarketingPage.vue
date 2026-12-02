<script setup>
/**
 * Halaman Digital Marketing — dipisah total dari halaman Teknikal Admin.
 * Berisi alur kerja kampanye, flyer, video, dan bukti Ads Manager per brand.
 */
import { ref, computed } from 'vue'
import { useI18n } from 'vue-i18n'
import {
  Target, Palette, Megaphone, TrendingUp, MessageSquare, ArrowUpRight,
} from 'lucide-vue-next'
import {
  PERIOD, activePeriod, activeMeta, PROOFS_NSM, PROOFS_IWASH,
  FLYERS, VIDEOS, formatIDR, jutaStr, roasStr, compactNum,
} from './composables/usePortfolio'

const { t, locale } = useI18n()
const period = activePeriod
const meta = activeMeta

const zoom = ref(null)
const proofUrl = f => `/media/proof/${f}.webp`
const flyerUrl = f => `/media/flyers/${f}.webp`
const posterUrl = f => `/media/posters/${f}.webp`

const byPeriod = list => computed(() =>
  PERIOD.value === 'all'
    ? list
    : list.filter(p => p.period === PERIOD.value || p.period === 'span')
)
const proofsNsm = byPeriod(PROOFS_NSM)
const proofsIwash = byPeriod(PROOFS_IWASH)

const flyerCount = computed(() => FLYERS.length)
const videoCount = computed(() => VIDEOS.length)

const steps = [
  'mkt_step1', 'mkt_step2', 'mkt_step3', 'mkt_step4', 'mkt_step5',
]

const stats = computed(() => [
  { label: t('mk_page.s_chats'), value: compactNum(meta.value.chats, locale.value) },
  { label: t('mk_page.s_reach'), value: compactNum(meta.value.reach, locale.value) },
  { label: t('mk_page.s_spend'), value: 'Rp ' + jutaStr(meta.value.spend, locale.value, 2) + ' Jt' },
  { label: t('mk_page.s_cpr'), value: formatIDR(meta.value.cost_per_chat) },
])

const results = computed(() => [
  { label: t('mk_page.r_deals'), value: period.value.deals },
  { label: t('mk_page.r_revenue'), value: 'Rp ' + jutaStr(period.value.revenue, locale.value, 1) + ' Jt' },
  { label: t('mk_page.r_roas'), value: roasStr(period.value.roas, locale.value) + 'x' },
])

const pills = [
  { id: 'all', key: 'mk_page.p_all' },
  { id: '2025', key: 'mk_page.p_2025' },
  { id: '2026', key: 'mk_page.p_2026' },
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
          ← {{ t('mk_page.back') }}
        </a>

        <p class="mt-6 text-[10.5px] font-bold uppercase tracking-wide2 text-amber-deep">
          {{ t('mk_page.eyebrow') }}
        </p>
        <h1 class="mt-2 font-display text-display-sm font-extrabold text-ink">
          {{ t('mk_page.title') }}
        </h1>
        <p class="mt-3 max-w-2xl text-[14.5px] leading-relaxed text-ink/60">
          {{ t('mk_page.lead') }}
        </p>
      </div>
    </section>

    <!-- Filter periode -->
    <section class="px-5 pb-2 sm:px-8">
      <div class="mx-auto max-w-shell">
        <p class="mb-2 text-[10px] font-bold uppercase tracking-wide2 text-ink/35">
          {{ t('mk_page.period_label') }}
        </p>
        <div class="inline-flex rounded-pill border border-ink/15 bg-white p-1 shadow-soft">
          <button
            v-for="p in pills"
            :key="p.id"
            type="button"
            class="rounded-pill px-4 py-2 text-[12.5px] font-bold transition-colors sm:px-5"
            :class="PERIOD === p.id ? 'bg-ink text-white' : 'text-ink/55 hover:text-ink'"
            @click="PERIOD = p.id"
          >{{ t(p.key) }}</button>
        </div>
      </div>
    </section>

    <!-- Angka kunci -->
    <section class="px-5 py-8 sm:px-8">
      <div class="mx-auto max-w-shell">
        <div class="grid gap-2.5 sm:grid-cols-2 lg:grid-cols-4">
          <div
            v-for="s in stats"
            :key="s.label"
            class="rounded-card bg-ink p-4 shadow-soft"
          >
            <p class="font-display text-[19px] font-extrabold leading-none text-white tabular-figures">
              {{ s.value }}
            </p>
            <p class="mt-1.5 text-[9.5px] font-medium uppercase tracking-wide2 text-white/35">
              {{ s.label }}
            </p>
          </div>
        </div>

        <div class="mt-2.5 grid gap-2.5 sm:grid-cols-3">
          <div
            v-for="r in results"
            :key="r.label"
            class="rounded-card border border-ink/8 bg-white p-4 shadow-soft"
          >
            <p class="font-display text-[19px] font-extrabold leading-none text-ink tabular-figures">
              {{ r.value }}
            </p>
            <p class="mt-1.5 text-[9.5px] font-medium uppercase tracking-wide2 text-ink/35">
              {{ r.label }}
            </p>
          </div>
        </div>
      </div>
    </section>

    <!-- Alur kerja -->
    <section class="px-5 pb-6 sm:px-8">
      <div class="mx-auto max-w-shell">
        <h2 class="font-display text-lg font-extrabold text-ink">{{ t('mk_page.how_title') }}</h2>
        <div class="mt-4 grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
          <div
            v-for="(s, i) in steps"
            :key="s"
            class="rounded-card border border-ink/8 bg-white p-5 shadow-soft"
          >
            <span class="font-mono text-[11px] font-bold text-amber-deep">
              {{ String(i + 1).padStart(2, '0') }}
            </span>
            <p class="mt-2 text-[13px] leading-relaxed text-ink/70">{{ t(`mk_page.${s}`) }}</p>
          </div>
        </div>
      </div>
    </section>

    <!-- Bukti Ads: NSM -->
    <section class="px-5 py-8 sm:px-8">
      <div class="mx-auto max-w-shell">
        <h2 class="flex items-center gap-2 font-display text-lg font-extrabold text-ink">
          <span class="h-2 w-2 rounded-full bg-amber"></span>
          {{ t('mk_page.proof_nsm') }}
        </h2>
        <p class="mt-2 max-w-2xl text-[13px] leading-relaxed text-ink/55">{{ t('mk_page.proof_nsm_desc') }}</p>

        <div class="mt-4 space-y-3">
          <figure
            v-for="p in proofsNsm"
            :key="p.file"
            class="group cursor-zoom-in overflow-hidden rounded-card border border-ink/8 bg-white shadow-soft transition-shadow hover:shadow-lift"
            @click="zoom = { kind: 'proof', item: p }"
          >
            <div class="bg-[#1c1b19] p-2 sm:p-3">
              <img
                :src="proofUrl(p.file)"
                :alt="locale === 'id' ? p.title_id : p.title_en"
                class="w-full rounded-[10px]"
                loading="lazy"
                decoding="async"
              />
            </div>
            <figcaption class="flex flex-wrap items-baseline gap-x-3 gap-y-1 border-t border-ink/8 px-4 py-3">
              <p class="text-[12.5px] font-bold text-ink">{{ locale === 'id' ? p.title_id : p.title_en }}</p>
              <p class="font-mono text-[10.5px] text-ink/45">{{ locale === 'id' ? p.note_id : p.note_en }}</p>
              <span class="ml-auto rounded-pill bg-amber/12 px-2.5 py-1 text-[9px] font-bold uppercase tracking-wide2 text-amber-deep">
                {{ t('mk_page.zoom') }}
              </span>
            </figcaption>
          </figure>
        </div>
      </div>
    </section>

    <!-- Bukti Ads: IWASH -->
    <section class="px-5 pb-8 sm:px-8">
      <div class="mx-auto max-w-shell">
        <h2 class="flex items-center gap-2 font-display text-lg font-extrabold text-ink">
          <span class="h-2 w-2 rounded-full bg-sage"></span>
          {{ t('mk_page.proof_iwash') }}
        </h2>
        <p class="mt-2 max-w-2xl text-[13px] leading-relaxed text-ink/55">{{ t('mk_page.proof_iwash_desc') }}</p>

        <div class="mt-4 space-y-3">
          <figure
            v-for="p in proofsIwash"
            :key="p.file"
            class="group cursor-zoom-in overflow-hidden rounded-card border border-ink/8 bg-white shadow-soft transition-shadow hover:shadow-lift"
            @click="zoom = { kind: 'proof', item: p }"
          >
            <div class="bg-[#1c1b19] p-2 sm:p-3">
              <img
                :src="proofUrl(p.file)"
                :alt="locale === 'id' ? p.title_id : p.title_en"
                class="w-full rounded-[10px]"
                loading="lazy"
                decoding="async"
              />
            </div>
            <figcaption class="flex flex-wrap items-baseline gap-x-3 gap-y-1 border-t border-ink/8 px-4 py-3">
              <p class="text-[12.5px] font-bold text-ink">{{ locale === 'id' ? p.title_id : p.title_en }}</p>
              <p class="font-mono text-[10.5px] text-ink/45">{{ locale === 'id' ? p.note_id : p.note_en }}</p>
              <span class="ml-auto rounded-pill bg-amber/12 px-2.5 py-1 text-[9px] font-bold uppercase tracking-wide2 text-amber-deep">
                {{ t('mk_page.zoom') }}
              </span>
            </figcaption>
          </figure>
        </div>
      </div>
    </section>

    <!-- Flyer -->
    <section class="px-5 pb-8 sm:px-8">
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

    <!-- Video -->
    <section class="px-5 pb-10 sm:px-8">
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

    <!-- CTA balik -->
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
              v-if="zoom.kind === 'proof'"
              :src="proofUrl(zoom.item.file)"
              alt=""
              class="w-full rounded-card"
            />
            <img
              v-else-if="zoom.kind === 'flyer'"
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
