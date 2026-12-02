import { ref, computed } from 'vue'
import data from '../data/portfolio_data.json'

/**
 * State global portofolio.
 *
 * Filter sekarang HANYA periode (Semua / 2025 / 2026) — sesuai permintaan
 * SyaSya: sebelumnya ada dua lapis filter (baris bisnis + periode) yang
 * membuat pembaca bingung harus mulai membaca dari mana.
 */
export const PERIOD = ref('all')   // 'all' | '2025' | '2026'

export const PORTFOLIO = data
export const PERIODS = data.periods
export const META_ADS = data.meta_ads
export const LINES = data.business_lines
export const LINE_BY_ID = Object.fromEntries(LINES.map(l => [l.id, l]))

/* ── agregat periode aktif ─────────────────────────────────────────── */

export const activePeriod = computed(() => PERIODS[PERIOD.value] || PERIODS.all)
export const activeMeta = computed(() => META_ADS[PERIOD.value] || META_ADS.all)

/* ── seri bulanan (semua lini digabung) ────────────────────────────── */

export const monthlySeries = computed(() => {
  const map = new Map()
  for (const line of LINES) {
    for (const m of line.monthly) {
      if (PERIOD.value !== 'all' && m.year !== Number(PERIOD.value)) continue
      const cur = map.get(m.period) || {
        period: m.period,
        year: m.year,
        label_id: m.label_id,
        label_en: m.label_en,
        short_id: m.short_id,
        short_en: m.short_en,
        ad_spend: 0,
        revenue: 0,
      }
      cur.ad_spend += m.ad_spend
      cur.revenue += m.revenue
      map.set(m.period, cur)
    }
  }
  return [...map.values()].sort((a, b) => a.period.localeCompare(b.period))
})

/* ── daftar deal, dikelompokkan per bulan ──────────────────────────── */

export const groupedDeals = computed(() => {
  const rows = []
  for (const line of LINES) {
    for (const d of line.deals_list) {
      if (PERIOD.value !== 'all' && d.year !== Number(PERIOD.value)) continue
      rows.push({ ...d, line: line.id })
    }
  }
  rows.sort((a, b) => a.period.localeCompare(b.period) || b.deal_value - a.deal_value)

  const groups = []
  for (const row of rows) {
    const last = groups[groups.length - 1]
    if (last && last.period === row.period) {
      last.rows.push(row)
      last.total += row.deal_value
    } else {
      groups.push({
        period: row.period,
        month_label: row.month_label,
        rows: [row],
        total: row.deal_value,
      })
    }
  }
  return groups
})

export const allDealRows = computed(() => groupedDeals.value.flatMap(g => g.rows))

/* ── kampanye Meta (ISO) difilter periode ──────────────────────────── */

export const filteredCampaigns = computed(() =>
  PERIOD.value === 'all'
    ? PORTFOLIO.campaigns
    : PORTFOLIO.campaigns.filter(c => c.period.includes(PERIOD.value))
)

/* ── galeri karya ──────────────────────────────────────────────────── */

export const FLYERS = [
  { file: '01_nsm_midyear_sale', brand: 'iso', title_id: 'Mid Year Sale — Sertifikasi ISO', title_en: 'Mid Year Sale — ISO Certification', tag_id: 'Promo musiman', tag_en: 'Seasonal promo' },
  { file: '02_nsm_dapur_mbg_iso', brand: 'iso', title_id: 'Dapur MBG — Cegah Keracunan Massal', title_en: 'MBG Kitchen — Prevent Mass Poisoning', tag_id: 'Edukasi regulasi', tag_en: 'Regulatory education' },
  { file: '03_nsm_endyear_sale_12pct', brand: 'iso', title_id: 'Endyear Sale — Diskon 12%', title_en: 'Endyear Sale — 12% Off', tag_id: 'Promo musiman', tag_en: 'Seasonal promo' },
  { file: '04_nsm_bundling_iso', brand: 'iso', title_id: 'Paket Bundling ISO 9001 + 14001 + 45001', title_en: 'ISO Bundling Package 9001 + 14001 + 45001', tag_id: 'Penawaran paket', tag_en: 'Bundle offer' },
  { file: '05_nsm_kemerdekaan', brand: 'iso', title_id: 'Promo Spesial Kemerdekaan', title_en: 'Independence Day Special', tag_id: 'Promo musiman', tag_en: 'Seasonal promo' },
  { file: '06_nsm_iso_dapur_mbg_kemerdekaan', brand: 'iso', title_id: 'Dapur MBG — Halal + ISO + HACCP', title_en: 'MBG Kitchen — Halal + ISO + HACCP', tag_id: 'Edukasi regulasi', tag_en: 'Regulatory education' },
  { file: '01_iwash_valentine_14pct_feb2025', brand: 'iwash', title_id: 'Valentine Days — Diskon 14%', title_en: 'Valentine Days — 14% Off', tag_id: 'Promo musiman', tag_en: 'Seasonal promo' },
  { file: '02_iwash_ramadhan_mar2025', brand: 'iwash', title_id: 'Promo Ramadhan — Deep Cleaning', title_en: 'Ramadan Promo — Deep Cleaning', tag_id: 'Promo musiman', tag_en: 'Seasonal promo' },
  { file: '03_iwash_christmas_15pct_dec2025', brand: 'iwash', title_id: 'Christmas — Diskon 15%', title_en: 'Christmas — 15% Off', tag_id: 'Promo musiman', tag_en: 'Seasonal promo' },
  { file: '04_iwash_why_choose_us', brand: 'iwash', title_id: 'Kenapa Pilih Iwash Indonesia', title_en: 'Why Choose Iwash Indonesia', tag_id: 'Awareness', tag_en: 'Awareness' },
  { file: '05_iwash_diskon15_batik', brand: 'iwash', title_id: 'Diskon 15% — Edisi Batik', title_en: '15% Off — Batik Edition', tag_id: 'Promo musiman', tag_en: 'Seasonal promo' },

  /* ── batch 3 (des 2026) ─────────────────────────────────────────── */
  { file: '07_nsm_promo_member', brand: 'iso', title_id: 'Promo for Member — HIPMI & JCI', title_en: 'Member Promo — HIPMI & JCI', tag_id: 'Kolaborasi komunitas', tag_en: 'Community collab' },
  { file: '08_nsm_iso_5jt', brand: 'iso', title_id: 'Promo Sertifikasi ISO — Mulai 5 Juta', title_en: 'ISO Certification — From 5 Million', tag_id: 'Promo harga', tag_en: 'Price promo' },
  { file: '09_nsm_bundling_3_sekaligus', brand: 'iso', title_id: 'Bundling 3 Sekaligus — 9001 + 14001 + 45001', title_en: 'Triple Bundle — 9001 + 14001 + 45001', tag_id: 'Penawaran paket', tag_en: 'Bundle offer' },
  { file: '10_nsm_lebaran_2025', brand: 'iso', title_id: 'Promo Spesial Lebaran 2025', title_en: 'Eid Special 2025', tag_id: 'Promo musiman', tag_en: 'Seasonal promo' },
  { file: '11_nsm_hut_surabaya_2025', brand: 'iso', title_id: 'HUT Kota Surabaya 2025', title_en: 'Surabaya City Anniversary 2025', tag_id: 'Promo musiman', tag_en: 'Seasonal promo' },

  { file: '06_iwash_ramadhan_2026', brand: 'iwash', title_id: 'Promo Ramadhan 2026 — Diskon 15%', title_en: 'Ramadan 2026 — 15% Off', tag_id: 'Promo musiman', tag_en: 'Seasonal promo' },
  { file: '07_iwash_promo_gajian', brand: 'iwash', title_id: 'Promo Gajian — Gratis 1 Kasur + 1 Sofa', title_en: 'Payday Promo — Free Mattress + Sofa', tag_id: 'Promo musiman', tag_en: 'Seasonal promo' },
  { file: '08_iwash_imlek_cs', brand: 'iwash', title_id: 'Promo Imlek — Direct ke CS', title_en: 'Lunar New Year — Direct to CS', tag_id: 'Promo musiman', tag_en: 'Seasonal promo' },
  { file: '09_iwash_valentine_2026', brand: 'iwash', title_id: 'Valentine 2026 — Diskon 14%', title_en: 'Valentine 2026 — 14% Off', tag_id: 'Promo musiman', tag_en: 'Seasonal promo' },
  { file: '10_iwash_imlek_diskon10', brand: 'iwash', title_id: 'Imlek — Diskon 10%', title_en: 'Lunar New Year — 10% Off', tag_id: 'Promo musiman', tag_en: 'Seasonal promo' },
  { file: '11_iwash_promo_55', brand: 'iwash', title_id: 'Promo 5.5 — Gratis Cuci Kasur & Sofa', title_en: '5.5 Promo — Free Mattress & Sofa', tag_id: 'Promo musiman', tag_en: 'Seasonal promo' },
]

export const VIDEOS = [
  { file: '01_iso_promo_v1', poster: '01_iso_promo_v1_mid', brand: 'iso', ratio: '9:16', duration: '0:40', title_id: 'Sertifikasi ISO — Risiko yang Bisa Dicegah', title_en: 'ISO Certification — Preventable Risks' },
  { file: '02_iso_promo_v2', poster: '02_iso_promo_v2_mid', brand: 'iso', ratio: '4:5', duration: '0:16', title_id: 'Rapat Koordinasi Klien', title_en: 'Client Coordination Meeting' },
  { file: '03_iso_promo_v3_mbg', poster: '03_iso_promo_v3_mbg_mid', brand: 'iso', ratio: '9:16', duration: '0:36', title_id: 'Dapur MBG — Standar Wajib', title_en: 'MBG Kitchen — Mandatory Standards' },
  { file: '04_iwash_valentine_2025', poster: '04_iwash_valentine_2025_mid', brand: 'iwash', ratio: '9:16', duration: '0:16', title_id: 'Valentine — Cuci Sofa & Kasur', title_en: 'Valentine — Sofa & Mattress Cleaning' },
  { file: '05_iwash_puasa_2025', poster: '05_iwash_puasa_2025_mid', brand: 'iwash', ratio: '9:16', duration: '0:27', title_id: 'Testimoni Puasa — Bisa Cuci Sofa & Kasur', title_en: 'Ramadan Testimonial — Sofa & Mattress' },
  { file: '06_iwash_hut_surabaya_2025', poster: '06_iwash_hut_surabaya_2025_mid', brand: 'iwash', ratio: '9:16', duration: '0:23', title_id: 'HUT Surabaya — Di Balik Outlet Iwash', title_en: 'Surabaya Anniversary — Inside Iwash' },
  { file: '07_hut_kantor', poster: '07_hut_kantor_mid', brand: 'iso', ratio: '16:9', duration: '2:05', title_id: 'Ucapan HUT ACM ke-15', title_en: 'ACM 15th Anniversary Message' },

  /* ── batch 3 (des 2026) ─────────────────────────────────────────── */
  { file: '04_iso_mayday_2026', poster: '04_iso_mayday_2026_mid', brand: 'iso', ratio: '9:16', duration: '0:34', title_id: 'Promo May Day 2026 — 1–10 Mei', title_en: 'May Day Promo 2026 — 1–10 May' },
  { file: '05_iso_alur_sertifikasi', poster: '05_iso_alur_sertifikasi_mid', brand: 'iso', ratio: '9:16', duration: '0:28', title_id: 'Alur Pengajuan Sertifikasi ISO', title_en: 'ISO Certification Application Flow' },
  { file: '08_iwash_promo_spesial', poster: '08_iwash_promo_spesial_mid', brand: 'iwash', ratio: '9:16', duration: '0:27', title_id: 'Puasa — Badan Lemes, Sofa Kotor', title_en: 'Fasting — Tired Body, Dirty Sofa' },
  { file: '09_iwash_diskon15', poster: '09_iwash_diskon15_mid', brand: 'iwash', ratio: '9:16', duration: '0:38', title_id: 'Demo Deep Cleaning + Diskon 15%', title_en: 'Deep Cleaning Demo + 15% Off' },
  { file: '10_iwash_ramadhan_2026', poster: '10_iwash_ramadhan_2026_mid', brand: 'iwash', ratio: '9:16', duration: '0:30', title_id: 'Promo Ramadhan — 18–28 Maret 2026', title_en: 'Ramadan Promo — 18–28 March 2026' },
  { file: '11_iwash_ramadhan_feb2026', poster: '11_iwash_ramadhan_feb2026_mid', brand: 'iwash', ratio: '9:16', duration: '0:27', title_id: 'Promo Ramadhan — 18–28 Februari 2026', title_en: 'Ramadan Promo — 18–28 February 2026' },
]

/* ── bukti screenshot Ads Manager — dipisah per brand ────────────────── */
/* Urutan array = urutan tampil: 2025 di atas, 2026 di bawah.            */

export const PROOFS_NSM = [
  {
    file: 'metaads_03_jan_apr2025',
    period: '2025',
    title_id: 'Konten Ads Jan–Apr 2025 — 5 kampanye',
    title_en: 'January–April 2025 content ads — 5 campaigns',
    note_id: '5 kampanye Jan–Apr · total 2025–2026: 26 kampanye · 607 percakapan · Rp 8,70 Jt',
    note_en: '5 campaigns Jan–Apr · 2025–2026 total: 26 campaigns · 607 conversations · Rp 8.70M',
  },
  {
    file: 'metaads_02_sep2025_mei2025',
    period: '2025',
    title_id: 'Ads Mei – Sep 2025 — tren CTR naik',
    title_en: 'Ads May – Sep 2025 — rising CTR trend',
    note_id: 'CTR naik dari 0,68% (Sep) ke 3,82% (Mei)',
    note_en: 'CTR rising from 0.68% (Sep) to 3.82% (May)',
  },
  {
    file: 'metaads_05_feb_okt_2026',
    period: 'span', // melintasi 2025 & 2026 -> selalu tampil
    title_id: 'Ads Okt 2025 – Feb 2026 — efisiensi per bulan',
    title_en: 'Ads Oct 2025 – Feb 2026 — monthly efficiency',
    note_id: 'November 2025 terbaik: 75 percakapan · CPR Rp 5.435 · reach 12.611',
    note_en: 'Best month Nov 2025: 75 conversations · CPR Rp 5,435 · 12,611 reach',
  },
  {
    file: 'metaads_01_mei2026',
    period: '2026',
    title_id: 'Ads NSM Mar–Mei 2026 — performa bulanan',
    title_en: 'NSM Ads Mar–May 2026 — monthly performance',
    note_id: 'Reach 23.831 · Impresi 26.518 · 21 percakapan · CPR Rp 30.980',
    note_en: 'Reach 23,831 · 26,518 impressions · 21 conversations · CPR Rp 30,980',
  },
  {
    file: 'metaads_06_jun_nov_2026',
    period: '2026',
    title_id: 'Ads NSM Jun–Nov 2026 — performa per bulan',
    title_en: 'NSM Ads Jun–Nov 2026 — monthly performance',
    note_id: 'Nov terluas: reach 34.929 · Agu terefisien: CPR Rp 9.930',
    note_en: 'Widest Nov: 34,929 reach · most efficient Aug: CPR Rp 9,930',
  },
]

export const PROOFS_IWASH = [
  {
    file: 'metaads_07_iwash_2025',
    period: '2025',
    title_id: 'Ads IWASH 2025 — Feb sampai Sep',
    title_en: 'IWASH Ads 2025 — Feb through Sep',
    note_id: '123 percakapan · spend Rp 1,11 Jt · CPR terbaik Rp 5.312 (Mei)',
    note_en: '123 conversations · Rp 1.11M spend · best CPR Rp 5,312 (May)',
  },
]

/* ── formatter ─────────────────────────────────────────────────────── */

export function formatIDR(value) {
  return 'Rp ' + Number(value).toLocaleString('id-ID')
}

/** 229_080_000 -> "229,1" (id) / "229.1" (en); digits=2 -> "8,75" */
export function jutaStr(value, locale = 'id', digits = 1) {
  const v = (value / 1_000_000).toFixed(digits)
  return locale === 'id' ? v.replace('.', ',') : v
}

/** 218_070 -> "218,1 rb" */
export function ribuStr(value, locale = 'id') {
  const v = (value / 1_000).toFixed(0)
  return locale === 'id'
    ? Number(v).toLocaleString('id-ID') + ' rb'
    : Number(v).toLocaleString('en-US') + 'K'
}

export function compactNum(value, locale = 'id') {
  if (value >= 1_000_000) return jutaStr(value, locale, 1) + (locale === 'id' ? ' Jt' : 'M')
  if (value >= 1_000) return ribuStr(value, locale)
  return String(value)
}

/**
 * ROAS dengan pemisah desimal sesuai locale.
 * 23.06 -> "23,06" (id) / "23.06" (en)
 * Aturan situs: SEMUA angka desimal pakai koma di locale id.
 */
export function roasStr(value, locale = 'id', digits = 2) {
  const v = Number(value).toFixed(digits)
  return locale === 'id' ? v.replace('.', ',') : v
}
