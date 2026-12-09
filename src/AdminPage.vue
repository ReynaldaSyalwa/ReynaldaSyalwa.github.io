<script setup>
/**
 * Halaman Teknikal Admin — dipisah total dari halaman digital marketing.
 *
 * Catatan: sebelumnya halaman ini menampilkan dua screenshot tabel (log request
 * sertifikat & log sertifikat training) yang ternyata masih template kosong —
 * nama peserta "XXXXX", perusahaan "PT. XYZ", dan tanggal yang sama di semua
 * baris. Data contoh seperti itu tidak pantas tampil di portofolio publik, jadi
 * diganti tabel rekap yang benar-benar dihitung dari data closing.
 */
import { useI18n } from 'vue-i18n'
import { ArrowUpRight } from 'lucide-vue-next'
import { PORTFOLIO, formatIDR } from './composables/usePortfolio'

const { t, locale } = useI18n()

const iso = PORTFOLIO.business_lines.find(l => l.id === 'iso')

// Rekap klien sertifikasi: dari deals_list, dikelompokkan per bulan.
const months = (() => {
  const groups = []
  for (const d of iso.deals_list) {
    const last = groups[groups.length - 1]
    if (last && last.period === d.period) {
      last.rows.push(d)
      last.total += d.deal_value
    } else {
      groups.push({ period: d.period, month_label: d.month_label, rows: [d], total: d.deal_value })
    }
  }
  return groups
})()

const totalDeals = iso.deals_list.length
const totalValue = iso.deals_list.reduce((a, d) => a + d.deal_value, 0)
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
    <section class="px-5 pb-10 sm:px-8">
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

    <!-- Rekap klien sertifikasi: data nyata, bukan contoh -->
    <section class="px-5 pb-14 sm:px-8 sm:pb-20">
      <div class="mx-auto max-w-shell">
        <h2 class="font-display text-lg font-extrabold text-ink">
          {{ t('admin_page.docs_title') }}
        </h2>
        <p class="mt-2 max-w-2xl text-[13.5px] leading-relaxed text-ink/55">
          {{ t('admin_page.docs_desc') }}
        </p>

        <div class="mt-6 overflow-hidden rounded-card border border-ink/8 bg-white shadow-soft">
          <div class="flex items-center justify-between border-b border-ink/8 px-5 py-3.5">
            <p class="text-[12.5px] font-bold text-ink">{{ t('admin_page.recap_table') }}</p>
            <span class="rounded-pill bg-ink/5 px-2.5 py-1 font-mono text-[10.5px] text-ink/50 tabular-figures">
              {{ totalDeals }} {{ locale === 'id' ? 'deal' : 'deals' }}
            </span>
          </div>

          <div class="overflow-x-auto">
            <table class="w-full min-w-[560px] border-collapse text-left">
              <thead>
                <tr class="border-b border-ink/8 bg-ink/[0.02]">
                  <th class="px-5 py-2.5 text-[9.5px] font-bold uppercase tracking-wide2 text-ink/40">{{ t('admin_page.col_month') }}</th>
                  <th class="px-5 py-2.5 text-[9.5px] font-bold uppercase tracking-wide2 text-ink/40">{{ t('admin_page.col_client') }}</th>
                  <th class="px-5 py-2.5 text-[9.5px] font-bold uppercase tracking-wide2 text-ink/40">{{ t('admin_page.col_service') }}</th>
                  <th class="px-5 py-2.5 text-right text-[9.5px] font-bold uppercase tracking-wide2 text-ink/40">{{ t('admin_page.col_value') }}</th>
                </tr>
              </thead>
              <tbody>
                <template v-for="g in months" :key="g.period">
                  <tr class="border-b border-ink/5 bg-cream/40">
                    <td class="px-5 py-2 text-[10.5px] font-bold uppercase tracking-wide2 text-amber-deep">
                      {{ g.month_label }}
                    </td>
                    <td class="px-5 py-2 font-mono text-[10.5px] text-ink/35">
                      {{ g.rows.length }} {{ locale === 'id' ? 'klien' : 'clients' }}
                    </td>
                    <td />
                    <td class="px-5 py-2 text-right font-mono text-[11px] font-semibold text-ink/70">
                      {{ formatIDR(g.total) }}
                    </td>
                  </tr>
                  <tr
                    v-for="row in g.rows"
                    :key="`${g.period}-${row.client}`"
                    class="border-b border-ink/5 last:border-0 hover:bg-ink/[0.015]"
                  >
                    <td />
                    <td class="px-5 py-2 text-[12px] font-medium text-ink">{{ row.client_full_masked || row.client }}</td>
                    <td class="px-5 py-2 text-[11.5px] text-ink/50">{{ row.service }}</td>
                    <td class="px-5 py-2 text-right font-mono text-[11.5px] text-ink/55">{{ formatIDR(row.deal_value) }}</td>
                  </tr>
                </template>
              </tbody>
              <tfoot>
                <tr class="border-t border-ink/10 bg-ink/[0.03]">
                  <td colspan="3" class="px-5 py-2.5 text-[11px] font-bold uppercase tracking-wide2 text-ink/50">
                    Total
                  </td>
                  <td class="px-5 py-2.5 text-right font-mono text-[12px] font-bold text-ink">
                    {{ formatIDR(totalValue) }}
                  </td>
                </tr>
              </tfoot>
            </table>
          </div>

          <p class="border-t border-ink/8 px-5 py-3 text-[10.5px] leading-relaxed text-ink/40">
            {{ t('admin_page.recap_note') }}
          </p>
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
  </main>
</template>
