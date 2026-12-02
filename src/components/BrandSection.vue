<script setup>
import { useI18n } from 'vue-i18n'
import SectionBanner from './SectionBanner.vue'

const { t } = useI18n()
</script>

<template>
  <section id="brand" class="bg-cream pb-16 sm:pb-24">
    <SectionBanner
      :no="t('brand.index')"
      :part1="t('brand.title_part1')"
      :part2="t('brand.title_part2')"
      :part3="t('brand.title_part3')"
    />

    <div class="mx-auto max-w-shell px-5 pt-10 sm:px-8 sm:pt-14">
      <p class="max-w-2xl text-[14.5px] leading-relaxed text-ink/60" data-aos="fade-up">
        {{ t('brand.lead') }}
      </p>

      <!-- Dua kartu brand -->
      <div class="mt-8 grid gap-4 lg:grid-cols-2">
        <!-- NSM -->
        <article
          class="rounded-card border border-ink/8 bg-white p-6 shadow-soft sm:p-7"
          data-aos="fade-right"
        >
          <div class="flex items-start justify-between gap-4">
            <div>
              <p class="text-[10px] font-bold uppercase tracking-wide2 text-ink/35">B2B · Institusi</p>
              <h3 class="mt-1 font-display text-xl font-extrabold text-ink">{{ t('brand.brand_iso_name') }}</h3>
            </div>
            <span class="rounded-pill bg-ink px-3 py-1 text-[10px] font-bold uppercase tracking-wide2 text-white">ISO</span>
          </div>

          <p class="mt-3 text-[13.5px] leading-relaxed text-ink/60">{{ t('brand.brand_iso_desc') }}</p>

          <ul class="mt-4 space-y-1.5">
            <li class="flex items-start gap-2 text-[12.5px] text-ink/60">
              <span class="mt-1.5 h-1 w-1 shrink-0 rounded-full bg-amber" aria-hidden="true" />
              {{ t('brand.brand_iso_point1') }}
            </li>
            <li class="flex items-start gap-2 text-[12.5px] text-ink/60">
              <span class="mt-1.5 h-1 w-1 shrink-0 rounded-full bg-amber" aria-hidden="true" />
              {{ t('brand.brand_iso_point2') }}
            </li>
          </ul>
        </article>

        <!-- Iwash -->
        <article
          class="rounded-card border border-ink/8 bg-white p-6 shadow-soft sm:p-7"
          data-aos="fade-left"
          data-aos-delay="100"
        >
          <div class="flex items-start justify-between gap-4">
            <div>
              <p class="text-[10px] font-bold uppercase tracking-wide2 text-ink/35">B2C · Rumah tangga</p>
              <h3 class="mt-1 font-display text-xl font-extrabold text-ink">{{ t('brand.brand_iwash_name') }}</h3>
            </div>
            <span class="rounded-pill border border-ink/20 px-3 py-1 text-[10px] font-bold uppercase tracking-wide2 text-ink/70">IWASH</span>
          </div>

          <p class="mt-3 text-[13.5px] leading-relaxed text-ink/60">{{ t('brand.brand_iwash_desc') }}</p>

          <ul class="mt-4 space-y-1.5">
            <li class="flex items-start gap-2 text-[12.5px] text-ink/60">
              <span class="mt-1.5 h-1 w-1 shrink-0 rounded-full bg-sage" aria-hidden="true" />
              {{ t('brand.brand_iwash_point1') }}
            </li>
            <li class="flex items-start gap-2 text-[12.5px] text-ink/60">
              <span class="mt-1.5 h-1 w-1 shrink-0 rounded-full bg-sage" aria-hidden="true" />
              {{ t('brand.brand_iwash_point2') }}
            </li>
          </ul>
        </article>
      </div>

    </div>
  </section>
</template>
