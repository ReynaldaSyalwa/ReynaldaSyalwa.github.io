<script setup>
/**
 * Pendidikan — ditarik keluar dari blok Tentang supaya punya menu sendiri
 * di halaman home.
 */
import { useI18n } from 'vue-i18n'
import { GraduationCap } from 'lucide-vue-next'

const { t } = useI18n()
</script>

<template>
  <section id="education" class="bg-cream px-5 py-16 sm:px-8 sm:py-24">
    <div class="mx-auto max-w-shell">
      <div class="flex items-center gap-2" data-aos="fade-up">
        <GraduationCap class="h-5 w-5 text-amber-deep" />
        <h2 class="font-display text-display-sm font-extrabold text-ink">
          {{ t('about.education') }}
        </h2>
      </div>
      <p class="mt-3 max-w-2xl text-[14px] leading-relaxed text-ink/55" data-aos="fade-up" data-aos-delay="80">
        {{ t('education.lead') }}
      </p>

      <div class="mt-8 grid gap-3 sm:grid-cols-2">
        <!-- S1 -->
        <article
          class="rounded-card border border-ink/8 bg-white p-6 shadow-soft sm:p-7"
          data-aos="fade-up"
          data-aos-delay="120"
        >
          <div class="flex items-start justify-between gap-3">
            <div>
              <p class="text-[10px] font-bold uppercase tracking-wide2 text-amber-deep">
                {{ t('education.degree') }}
              </p>
              <h3 class="mt-1.5 font-display text-[17px] font-extrabold leading-snug text-ink">
                {{ t('about.edu_school') }}
              </h3>
              <p class="mt-1 text-[13px] text-ink/60">{{ t('about.edu_major') }}</p>
            </div>
            <span class="shrink-0 rounded-pill bg-ink/5 px-2.5 py-1 font-mono text-[10.5px] text-ink/50">
              {{ t('about.edu_years') }}
            </span>
          </div>
          <div class="mt-5 flex items-baseline gap-2 border-t border-ink/8 pt-4">
            <span class="font-display text-2xl font-extrabold leading-none text-ink tabular-figures">
              {{ t('about.edu_gpa') }}
            </span>
          </div>
        </article>

        <!-- SMK -->
        <article
          class="rounded-card border border-ink/8 bg-white p-6 shadow-soft sm:p-7"
          data-aos="fade-up"
          data-aos-delay="200"
        >
          <div class="flex items-start justify-between gap-3">
            <div>
              <p class="text-[10px] font-bold uppercase tracking-wide2 text-ink/35">
                {{ t('education.highschool') }}
              </p>
              <h3 class="mt-1.5 font-display text-[17px] font-extrabold leading-snug text-ink">
                {{ t('about.edu_high') }}
              </h3>
              <p class="mt-1 text-[13px] text-ink/60">{{ t('about.edu_high_major') }}</p>
            </div>
            <span class="shrink-0 rounded-pill bg-ink/5 px-2.5 py-1 font-mono text-[10.5px] text-ink/50">
              {{ t('about.edu_high_years') }}
            </span>
          </div>
          <div class="mt-5 border-t border-ink/8 pt-4">
            <p class="text-[12px] leading-relaxed text-ink/50">{{ t('education.highschool_note') }}</p>
          </div>
        </article>
      </div>
    </div>
  </section>
</template>
