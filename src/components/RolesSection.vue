<script setup>
/**
 * Dua divisi tempat saya bekerja — ditampilkan sejajar supaya tidak condong
 * ke salah satu sisi. Divisi Teknikal Administrasi memakai alur SOP
 * sertifikasi (tanpa menampilkan flowchart internalnya).
 */
import { ref } from 'vue'
import { useI18n } from 'vue-i18n'

const { t, tm } = useI18n()

const zoom = ref(false)

// Binding (bukan atribut statis) supaya Vite tidak meng-hash ulang file.
const clientProof = '/media/proof/client_01_wa_followup.webp'

const divisions = [
  {
    key: 'roles.tech',
    tag: 'roles.tech_tag',
    icon: 'tech',
    steps: 'roles.tech_steps',
    dark: false,
  },
  {
    key: 'roles.marketing',
    tag: 'roles.marketing_tag',
    icon: 'marketing',
    steps: 'roles.marketing_steps',
    dark: true,
  },
]
</script>

<template>
  <section id="roles" class="bg-cream px-5 py-16 sm:px-8 sm:py-24">
    <div class="mx-auto max-w-shell">
      <div class="max-w-2xl">
        <h2 class="font-display text-display-sm font-extrabold text-ink" data-aos="fade-up">
          {{ t('roles.title') }}
        </h2>
        <p class="mt-3 text-[14px] leading-relaxed text-ink/55" data-aos="fade-up" data-aos-delay="80">
          {{ t('roles.lead') }}
        </p>
      </div>

      <div class="mt-10 grid gap-4 lg:grid-cols-2 lg:gap-5">
        <article
          v-for="(d, i) in divisions"
          :key="d.key"
          class="rounded-card p-6 shadow-soft sm:p-7"
          :class="d.dark ? 'bg-ink shadow-lift' : 'border border-ink/8 bg-white'"
          data-aos="fade-up"
          :data-aos-delay="i * 90"
        >
          <!-- Kepala kartu -->
          <div class="flex items-start justify-between gap-4">
            <div>
              <p
                class="text-[10px] font-bold uppercase tracking-wide2"
                :class="d.dark ? 'text-amber' : 'text-amber-deep'"
              >{{ t(d.tag) }}</p>
              <h3
                class="mt-2 font-display text-[17px] font-extrabold leading-snug"
                :class="d.dark ? 'text-white' : 'text-ink'"
              >{{ t(d.key) }}</h3>
            </div>
            <span
              class="mt-0.5 rounded-pill px-2.5 py-1 font-mono text-[10px] font-bold"
              :class="d.dark ? 'bg-white/10 text-white/60' : 'bg-ink/5 text-ink/45'"
            >{{ String(i + 1).padStart(2, '0') }}</span>
          </div>

          <p
            class="mt-3 text-[13.5px] leading-relaxed"
            :class="d.dark ? 'text-white/60' : 'text-ink/60'"
          >{{ t(`${d.key}_desc`) }}</p>

          <!-- Alur kerja -->
          <ol class="mt-5 space-y-3">
            <li
              v-for="(step, n) in tm(d.steps)"
              :key="n"
              class="flex items-start gap-3"
            >
              <span
                class="mt-0.5 shrink-0 font-mono text-[10.5px] font-bold"
                :class="d.dark ? 'text-amber' : 'text-amber-deep'"
              >{{ String(n + 1).padStart(2, '0') }}</span>
              <span
                class="text-[12.5px] leading-relaxed"
                :class="d.dark ? 'text-white/75' : 'text-ink/65'"
              >{{ step }}</span>
            </li>
          </ol>

          <!-- Hasil -->
          <p
            class="mt-5 border-t pt-4 text-[11.5px] leading-relaxed font-medium"
            :class="d.dark ? 'border-white/10 text-white/50' : 'border-ink/8 text-ink/45'"
          >{{ t(`${d.key}_result`) }}</p>
        </article>
      </div>

      <!-- Bukti penanganan klien -->
      <figure class="mt-4 overflow-hidden rounded-card border border-ink/8 bg-white shadow-soft" data-aos="fade-up">
        <div class="grid gap-5 p-5 sm:grid-cols-[1fr_240px] sm:items-center sm:p-6">
          <div>
            <p class="text-[10px] font-bold uppercase tracking-wide2 text-amber-deep">
              {{ t('roles.proof_tag') }}
            </p>
            <h3 class="mt-2 font-display text-[16px] font-extrabold leading-snug text-ink">
              {{ t('roles.proof_title') }}
            </h3>
            <p class="mt-2.5 text-[13px] leading-relaxed text-ink/60">
              {{ t('roles.proof_desc') }}
            </p>
          </div>
          <div class="relative cursor-zoom-in" @click="zoom = true">
            <img
              :src="clientProof"
              :alt="t('roles.proof_title')"
              class="w-full rounded-card border border-ink/8 shadow-soft"
              width="1254"
              height="1254"
              loading="lazy"
              decoding="async"
            />
            <span class="pointer-events-none absolute bottom-2 right-2 rounded-pill bg-ink/75 px-2.5 py-1 text-[9px] font-bold uppercase tracking-wide2 text-white/85 backdrop-blur-sm">
              {{ t('ads.proof_zoom') }}
            </span>
          </div>
        </div>
      </figure>
    </div>

    <!-- Lightbox bukti klien -->
    <Teleport to="body">
      <div
        v-if="zoom"
        class="fixed inset-0 z-[80] flex items-center justify-center bg-ink/85 p-4 backdrop-blur-sm"
        @click.self="zoom = false"
      >
        <div class="max-h-full w-full max-w-5xl overflow-hidden rounded-card bg-white shadow-lift">
          <div class="flex items-center justify-between gap-4 border-b border-ink/8 px-5 py-3">
            <p class="text-[13px] font-bold text-ink">{{ t('roles.proof_title') }}</p>
            <button
              type="button"
              class="rounded-pill bg-ink/5 px-3 py-1.5 text-[11.5px] font-bold text-ink/60 hover:bg-ink/10 hover:text-ink"
              @click="zoom = false"
            >{{ t('common.close') }}</button>
          </div>
          <div class="max-h-[78vh] overflow-auto bg-cream p-3">
            <img :src="clientProof" alt="" class="w-full rounded-card" />
          </div>
        </div>
      </div>
    </Teleport>
  </section>
</template>
