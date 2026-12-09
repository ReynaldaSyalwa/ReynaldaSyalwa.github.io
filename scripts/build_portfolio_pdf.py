#!/usr/bin/env python3
"""Bangun PDF portofolio Reynalda Vonna Syalwa dari data situs.

Sumber angka: src/data/portfolio_data.json (sama dengan yang dipakai website),
supaya PDF dan situs tidak pernah berbeda. Palet dan tipografi mengikuti
halaman web: cream #F7F5F0, ink #111111, amber #F5A24B.

Struktur (A4, 6 halaman):
  1  Sampul — nama, peran, kontak, strip angka kunci
  2  Profil + Pendidikan + Keahlian
  3  Pengalaman kerja
  4  Hasil kinerja digital marketing (angka, funnel, bukti Ads)
  5  Administrasi teknis (alur kerja + 2 dokumen bukti)
  6  Karya (flyer + video) + kontak penutup
"""
import json
from pathlib import Path

from PIL import Image as PILImage
from reportlab.lib.colors import HexColor, Color
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "src/data/portfolio_data.json").read_text())
FONTS = Path("/home/sya/.hermes/profiles/second-agent/cache/scratch/pdffonts")

CREAM = HexColor("#F7F5F0")
CREAM_2 = HexColor("#EFEBE2")
INK = HexColor("#111111")
AMBER = HexColor("#F5A24B")
AMBER_DEEP = HexColor("#C97A24")
SAGE = HexColor("#6E8F72")
GREY = HexColor("#6B675E")
LINE = HexColor("#D9D3C6")

W, H = A4
M = 46.0  # margin

# ── font ───────────────────────────────────────────────────────────────
pdfmetrics.registerFont(TTFont("Disp", FONTS / "Poppins-ExtraBold.ttf"))
pdfmetrics.registerFont(TTFont("DispB", FONTS / "Poppins-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DispS", FONTS / "Poppins-SemiBold.ttf"))
pdfmetrics.registerFont(TTFont("Body", FONTS / "Inter-400.ttf"))
pdfmetrics.registerFont(TTFont("BodyM", FONTS / "Inter-500.ttf"))
pdfmetrics.registerFont(TTFont("BodyS", FONTS / "Inter-600.ttf"))
pdfmetrics.registerFont(TTFont("BodyB", FONTS / "Inter-700.ttf"))

c = canvas.Canvas(str(ROOT / "Portofolio-Reynalda-Vonna-Syalwa.pdf"), pagesize=A4)
c.setTitle("Portofolio — Reynalda Vonna Syalwa")
c.setAuthor("Reynalda Vonna Syalwa")
c.setSubject("Digital Marketing & Technical Administration Portfolio")
c.setKeywords("portofolio, digital marketing, meta ads, administrasi teknis, ISO, IWASH")


# ── util ───────────────────────────────────────────────────────────────
def rupiah(n):
    return "Rp " + f"{n:,.0f}".replace(",", ".")


def juta(n, dec=1):
    s = f"{n / 1_000_000:.{dec}f}".replace(".", ",")
    return f"{s} Jt"


def wrap(text, font, size, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if pdfmetrics.stringWidth(trial, font, size) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def para(text, x, y, max_w, font="Body", size=9.2, leading=13.4,
         color=GREY, align="left"):
    """Tulis paragraf; kembalikan y akhir (di bawah teks)."""
    c.setFont(font, size)
    c.setFillColor(color)
    for ln in wrap(text, font, size, max_w):
        if align == "center":
            c.drawCentredString(x + max_w / 2, y, ln)
        else:
            c.drawString(x, y, ln)
        y -= leading
    return y


def label(text, x, y, size=6.8, color=GREY, font="BodyB", track=1.4):
    """Teks kapital ber-tracking."""
    c.setFont(font, size)
    c.setFillColor(color)
    cx = x
    for ch in text.upper():
        c.drawString(cx, y, ch)
        cx += pdfmetrics.stringWidth(ch, font, size) + track


def card(x, y, w, h, fill=None, stroke=LINE, radius=9, lw=0.6, shadow=False):
    if shadow:
        c.setFillColor(Color(0, 0, 0, 0.05))
        c.roundRect(x + 1.2, y - 1.6, w, h, radius, stroke=0, fill=1)
    if fill is not None:
        c.setFillColor(fill)
        c.roundRect(x, y, w, h, radius, stroke=0, fill=1)
    if stroke is not None:
        c.setStrokeColor(stroke)
        c.setLineWidth(lw)
        c.roundRect(x, y, w, h, radius, stroke=1, fill=0)


def chip(txt, x, y, font="BodyM", size=7.6, padx=6, h=13.5,
         fill=HexColor("#FFFFFF"), stroke=LINE, color=GREY):
    w = pdfmetrics.stringWidth(txt, font, size) + padx * 2
    c.setFillColor(fill)
    c.setStrokeColor(stroke)
    c.setLineWidth(0.6)
    c.roundRect(x, y, w, h, h / 2, stroke=1, fill=1)
    c.setFont(font, size)
    c.setFillColor(color)
    c.drawCentredString(x + w / 2, y + h / 2 - size * 0.34, txt)
    return w


def h1(text, y, size=30, x=M, color=INK):
    c.setFont("Disp", size)
    c.setFillColor(color)
    c.drawString(x, y, text)
    return y - size * 1.15


def section_head(no, title, y, sub=None):
    """Kepala bagian bergaya banner gelap seperti di web."""
    hh = 54
    c.setFillColor(INK)
    c.roundRect(M, y - hh, W - 2 * M, hh, 9, stroke=0, fill=1)
    c.setFont("Disp", 26)
    c.setFillColor(INK)
    c.setStrokeColor(Color(1, 1, 1, 0.28))
    c.setLineWidth(0.8)
    c.drawString(M + 18, y - 38, no)
    c.setFillColor(Color(1, 1, 1, 0.34))
    c.setFont("Disp", 26)
    nx = M + 18 + pdfmetrics.stringWidth(no, "Disp", 26) + 14
    c.setFillColor(HexColor("#FFFFFF"))
    c.drawString(nx, y - 38, title)
    return y - hh


def stat_block(x, y, w, value, caption, dark=False, amber=False, h=56):
    card(x, y - h, w, h,
         fill=INK if dark else HexColor("#FFFFFF"),
         stroke=None if dark else LINE, shadow=not dark)
    c.setFont("DispB", 17)
    c.setFillColor(AMBER if (dark or amber) else INK)
    c.drawString(x + 11, y - 24, value)
    c.setFont("BodyM", 6.2)
    c.setFillColor(Color(1, 1, 1, 0.42) if dark else HexColor("#A39D90"))
    c.drawString(x + 11, y - 40, caption.upper())


PAGE = {"n": 1}
TOTAL_PAGES = 6


def footer():
    """Nomor halaman di kanan bawah, garis tipis di atasnya."""
    PAGE["n"] += 1
    if PAGE["n"] == 1:
        return
    c.setStrokeColor(LINE)
    c.setLineWidth(0.5)
    c.line(M, 44, W - M, 44)
    c.setFont("BodyM", 6.6)
    c.setFillColor(HexColor("#BDB6A6"))
    c.drawString(M, 34, "Reynalda Vonna Syalwa — Portofolio")
    c.drawRightString(W - M, 34, f"{PAGE['n']:02d} / {TOTAL_PAGES}")


def image_fit(path, x, y, w, h, radius=5, bg=None):
    """Gambar utuh di dalam kotak (object-fit: contain) — untuk dokumen/flyer
    supaya isi tabel dan teks flyer tidak ikut terpotong."""
    if bg is not None:
        c.setFillColor(bg)
        c.roundRect(x, y, w, h, radius, stroke=0, fill=1)
    im = PILImage.open(path).convert("RGB")
    iw, ih = im.size
    scale = min(w / iw, h / ih)
    nw, nh = max(1, int(iw * scale)), max(1, int(ih * scale))
    im = im.resize((nw, nh), PILImage.Resampling.LANCZOS)
    c.drawImage(ImageReader(im), x + (w - nw) / 2, y + (h - nh) / 2, nw, nh, mask=None)
    c.setStrokeColor(LINE)
    c.setLineWidth(0.6)
    c.roundRect(x, y, w, h, radius, stroke=1, fill=0)


def image_cover(path, x, y, w, h, radius=7):
    """Gambar object-fit: cover di kotak w x h."""
    im = PILImage.open(path).convert("RGB")
    iw, ih = im.size
    scale = max(w / iw, h / ih)
    nw, nh = iw * scale, ih * scale
    im = im.resize((max(1, int(nw)), max(1, int(nh))), PILImage.Resampling.LANCZOS)
    left = (im.width - w) / 2
    top = (im.height - h) / 2
    im = im.crop((int(left), int(top), int(left + w), int(top + h)))
    c.drawImage(ImageReader(im), x, y, w, h, mask=None)
    c.setStrokeColor(LINE)
    c.setLineWidth(0.6)
    c.roundRect(x, y, w, h, radius, stroke=1, fill=0)


# ── ambil data ─────────────────────────────────────────────────────────
tot = DATA["totals"]
PER = DATA["periods"]
META = DATA["meta_ads"]
CAMPS = DATA["campaigns"]
ISO = DATA["business_lines"][0]
IWASH = DATA["business_lines"][1]
best = min(CAMPS, key=lambda x: x["cost_per_result"])
PROOF = ROOT / "public/media/proof"
FLY = ROOT / "public/media/flyers"
ADM = ROOT / "public/media/admin"

# ══════════════════════════════════════════════════════════════════════
# HALAMAN 1 — SAMPUL
# ══════════════════════════════════════════════════════════════════════
c.setFillColor(CREAM)
c.rect(0, 0, W, H, stroke=0, fill=1)

# blok amber diagonal di kanan atas
c.setFillColor(HexColor("#FBEFDD"))
c.circle(W + 40, H - 120, 210, stroke=0, fill=1)
c.setFillColor(AMBER)
c.circle(W + 40, H - 120, 150, stroke=0, fill=1)

label("PORTOFOLIO 2025 — 2026", M, H - 70, size=7.4, color=AMBER_DEEP, track=1.8)

y = H - 108
c.setFont("Disp", 33)
c.setFillColor(INK)
for ln in ("Reynalda Vonna", "Syalwa"):
    c.drawString(M, y, ln)
    y -= 37

c.setFont("DispS", 13)
c.setFillColor(AMBER_DEEP)
c.drawString(M, y - 2, "Digital Marketing & Technical Administration")
y -= 26

y = para(
    "Lulusan S1 Sistem Informasi Universitas Dinamika (IPK 3,78). Dua divisi "
    "berjalan bersamaan: menjalankan kampanye Meta Ads dan menutup penjualan, "
    "sekaligus mengolah data klien serta mengawal sertifikasi ISO sampai "
    "disetujui badan akreditasi Inggris (IASCB).",
    M, y, 300, size=9.3, leading=13.6,
)
y -= 6

# foto cutout
foto = ROOT / "public/media/profile/syasya-portrait.png"
if foto.exists():
    im = PILImage.open(foto)
    ratio = im.width / im.height
    ph = 128
    c.drawImage(ImageReader(str(foto)), W - M - ph * ratio, H - 240, ph * ratio, ph,
                mask="auto")

# kontak
y -= 10
c.setStrokeColor(LINE)
c.setLineWidth(0.6)
c.line(M, y, M + 300, y)
y -= 16

contacts = [
    ("Email", "vonnasyalwareynalda@gmail.com"),
    ("WhatsApp", "+62 895 3654 90053"),
    ("LinkedIn", "linkedin.com/in/reynalda-vonna-syalwa"),
    ("Portofolio", "reynaldasyalwa.github.io"),
]
for k, v in contacts:
    c.setFont("BodyM", 7)
    c.setFillColor(HexColor("#A39D90"))
    c.drawString(M, y, k.upper())
    c.setFont("BodyS", 9)
    c.setFillColor(INK)
    c.drawString(M + 66, y, v)
    y -= 15

# ── Profil singkat (dipindah ke sampul supaya halaman 1 tidak kosong) ──
y -= 14
label("PROFIL SINGKAT", M, y, size=6.8, color=HexColor("#A39D90"), track=1.5)
y -= 15
y = para(
    "Saya terbiasa mengelola proses administrasi, pengolahan data, penyusunan laporan, "
    "dan koordinasi pekerjaan secara terstruktur. Di sisi pemasaran, saya merancang materi "
    "promosi, menjalankan iklan berbayar, dan menindaklanjuti prospek sampai menjadi "
    "kesepakatan kerja sama.",
    M, y, W - 2 * M, size=9.1, leading=13.4,
)
y -= 4
y = para(
    "Kemampuan analitis, kreatif, dan komunikatif — dengan kebiasaan bekerja rapi: data klien "
    "tercatat, laporan bisa dibaca, dan setiap proses bisa ditelusuri ulang.",
    M, y, W - 2 * M, size=9.1, leading=13.4,
)
y -= 10

# dua peran sejajar
ROLES = [
    ("Digital Marketing", AMBER,
     "Kampanye Meta Ads, flyer & video promosi, konsultasi calon klien, invoice, dan laporan performa."),
    ("Administrasi Teknis", SAGE,
     "Rekap data klien, agreement, CPI berbahasa Inggris, dan pengawalan sertifikasi sampai approved IASCB."),
]
rw = (W - 2 * M - 10) / 2
rh = 54
for i, (head, color, desc) in enumerate(ROLES):
    x = M + i * (rw + 10)
    card(x, y - rh, rw, rh, fill=HexColor("#FFFFFF"), shadow=True)
    c.setFillColor(color)
    c.circle(x + 12, y - 16, 2.3, stroke=0, fill=1)
    c.setFont("DispS", 8.8)
    c.setFillColor(INK)
    c.drawString(x + 20, y - 19, head)
    c.setFont("Body", 7.5)
    c.setFillColor(GREY)
    dy = y - 32
    for ln in wrap(desc, "Body", 7.5, rw - 24)[:2]:
        c.drawString(x + 12, dy, ln)
        dy -= 9.8

# strip angka kunci
sy = 154
card(M, sy, W - 2 * M, 78, fill=INK, stroke=None, radius=11)
cols = [
    (str(tot["deals"]), "DEAL CLOSING"),
    (juta(tot["revenue"]), "OMZET CLOSING"),
    (f"{str(tot['roas']).replace('.', ',')}x", "BLENDED ROAS"),
    (f"{META['all']['campaigns']}", "KAMPANYE META ADS"),
]
cw = (W - 2 * M) / 4
for i, (val, cap) in enumerate(cols):
    x = M + i * cw + 16
    c.setFont("DispB", 19)
    c.setFillColor(AMBER)
    c.drawString(x, sy + 42, val)
    c.setFont("BodyM", 6.3)
    c.setFillColor(Color(1, 1, 1, 0.45))
    c.drawString(x, sy + 26, cap)
    if i:
        c.setStrokeColor(Color(1, 1, 1, 0.13))
        c.setLineWidth(0.6)
        c.line(M + i * cw, sy + 18, M + i * cw, sy + 60)

c.setFont("Body", 7.4)
c.setFillColor(HexColor("#A39D90"))
c.drawString(M, 62, "Surabaya, Jawa Timur, Indonesia")
c.drawRightString(W - M, 62, "reynaldasyalwa.github.io")
c.showPage()

# ══════════════════════════════════════════════════════════════════════
# HALAMAN 2 — PROFIL, PENDIDIKAN, KEAHLIAN
# ══════════════════════════════════════════════════════════════════════
c.setFillColor(CREAM)
c.rect(0, 0, W, H, stroke=0, fill=1)

y = H - 62
label("01", M, y, size=7.4, color=AMBER_DEEP, track=1.8)
y -= 22
c.setFont("Disp", 24)
c.setFillColor(INK)
c.drawString(M, y, "Pendidikan & Keahlian")
y -= 16
y = para(
    "Latar belakang formal dan daftar kemampuan yang saya pakai sehari-hari untuk "
    "menjalankan kampanye, membuat materi promosi, dan mengelola administrasi sertifikasi.",
    M, y, W - 2 * M, size=9.2, leading=13.6,
)
y -= 16

# Pendidikan
label("PENDIDIKAN", M, y, size=6.8, color=HexColor("#A39D90"), track=1.5)
y -= 12
edu = [
    ("Universitas Dinamika", "S1 Sistem Informasi", "2020 — 2024", "IPK 3,78"),
    ("SMK Negeri 5 Telkom", "Rekayasa Perangkat Lunak", "2017 — 2020", None),
]
eh = 54
for i, (school, major, years, gpa) in enumerate(edu):
    yy = y - i * (eh + 12)
    card(M, yy - eh, W - 2 * M, eh, fill=HexColor("#FFFFFF"), shadow=True)
    c.setFont("DispS", 11)
    c.setFillColor(INK)
    c.drawString(M + 14, yy - 20, school)
    c.setFont("Body", 8.4)
    c.setFillColor(GREY)
    c.drawString(M + 14, yy - 33, major)
    c.setFont("BodyM", 7.4)
    c.setFillColor(HexColor("#A39D90"))
    c.drawRightString(W - M - 14, yy - 20, years)
    if gpa:
        c.setFont("BodyS", 8.4)
        c.setFillColor(AMBER_DEEP)
        c.drawRightString(W - M - 14, yy - 33, gpa)
y -= 2 * (eh + 12) + 26

# Keahlian teknis
label("KEAHLIAN TEKNIS", M, y, size=6.8, color=HexColor("#A39D90"), track=1.5)
y -= 14
TECH = [
    "Strategi Pemasaran Digital", "Pengelolaan Media Sosial",
    "Perencanaan & Pembuatan Konten", "Penulisan Konten & Caption",
    "Pengelolaan Iklan Meta", "Desain Grafis & Komunikasi Visual",
    "Canva & Adobe Photoshop", "Penyuntingan Video",
    "Microsoft Office", "Pengelolaan Data & Dokumen",
    "Penyusunan Laporan", "Pembuatan Proposal & Invoice",
    "Administrasi & Pengarsipan",
]
cx, cy = M, y
for t in TECH:
    w = pdfmetrics.stringWidth(t, "BodyM", 7.6) + 14
    if cx + w > W - M:
        cx = M
        cy -= 23
    chip(t, cx, cy - 13.5, size=7.6, padx=7, h=13.5)
    cx += w + 6
y = cy - 13.5 - 28

# Non-teknis: dua kolom
label("KETERAMPILAN NON-TEKNIS", M, y, size=6.8, color=HexColor("#A39D90"), track=1.5)
y -= 10
SOFT = [
    "Berpikir Kreatif", "Kemampuan Memecahkan Masalah", "Komunikasi Efektif",
    "Ketelitian & Perhatian Detail", "Manajemen Waktu", "Kemampuan Beradaptasi",
    "Mengikuti Algoritma Tren", "Kerja Sama Tim", "Kemampuan Multitasking",
    "Berpikir Kritis", "Koordinasi Pekerjaan", "Konsultasi & Pelayanan Klien",
    "Negosiasi & Promosi Klien", "Bekerja di Bawah Tekanan",
]
col_w = (W - 2 * M - 16) / 2
for i, s in enumerate(SOFT):
    col, row = i // 7, i % 7
    x = M + col * (col_w + 16)
    yy = y - 14 - row * 16.4
    c.setFillColor(AMBER)
    c.circle(x + 1.6, yy + 2.4, 1.5, stroke=0, fill=1)
    c.setFont("Body", 8.4)
    c.setFillColor(HexColor("#4A463E"))
    c.drawString(x + 8, yy, s)

y = y - 14 - 7 * 16.4 - 26

# Tools
label("TOOLS", M, y, size=6.8, color=HexColor("#A39D90"), track=1.5)
y -= 12
TOOLS = [
    ("Desain & Konten", "Canva · Photoshop · CapCut · Figma"),
    ("Iklan & Performa", "Meta Ads Manager · Instagram Ads · Facebook Pages · WhatsApp Business"),
    ("Data & Administrasi", "Microsoft Word · Excel · PowerPoint · WordPress"),
]
tw = (W - 2 * M - 16) / 3
for i, (k, v) in enumerate(TOOLS):
    x = M + i * (tw + 8)
    card(x, y - 62, tw, 62, fill=HexColor("#FFFFFF"), shadow=True)
    c.setFont("BodyB", 6.4)
    c.setFillColor(AMBER_DEEP)
    c.drawString(x + 10, y - 18, k.upper())
    c.setFont("Body", 7.4)
    c.setFillColor(GREY)
    yy = y - 32
    for ln in wrap(v, "Body", 7.4, tw - 20):
        c.drawString(x + 10, yy, ln)
        yy -= 9.4
footer()
c.showPage()

# ══════════════════════════════════════════════════════════════════════
# HALAMAN 3 — PENGALAMAN
# ══════════════════════════════════════════════════════════════════════
c.setFillColor(CREAM)
c.rect(0, 0, W, H, stroke=0, fill=1)

y = H - 62
label("02", M, y, size=7.4, color=AMBER_DEEP, track=1.8)
y -= 22
c.setFont("Disp", 24)
c.setFillColor(INK)
c.drawString(M, y, "Pengalaman Kerja")
y -= 30

JOBS = [
    ("Nov 2023 — Sekarang", "PT. Anugrah Cipta Management", "Digital Marketing Specialist & Teknikal Administrasi (Purnawaktu)",
     "Mengelola kampanye Meta Ads untuk layanan sertifikasi ISO dengan penargetan demografis, "
     "membuat flyer dan video promosi, serta menjadi desainer kantor. Menangani konsultasi calon klien "
     "dari iklan, menindaklanjuti prospek, menyusun invoice, dan mengawal seluruh administrasi "
     "sertifikasi hingga sertifikat terbit dan disetujui IASCB."),
    ("Mar 2023 — Jul 2023", "PT. Solusi Eksplorasi Rembulan Utama — MSIB", "Desain Grafis & Designer UI/UX (Magang)",
     "Membuat materi promosi, konten visual komersial, dan video pemasaran untuk Instagram. "
     "Menganalisis tren, mengedit video lewat Canva & CapCut, serta merancang UI/UX di Figma "
     "hingga mockup dan prototipe aplikasi."),
    ("Feb 2023 — Mar 2023", "PT. Panal Kreasi Nusantara", "Digital Marketing & Desain Grafis (Magang)",
     "Membuat materi promosi dan konten visual untuk Instagram, mengoptimalkan kampanye Meta Ads "
     "dengan penyesuaian target audiens, serta membangun website WordPress perusahaan dan beberapa "
     "website klien."),
    ("Jan 2020 — Apr 2020", "Dinas Perumahan Rakyat & Kawasan Permukiman Aceh", "Pengembang Web & Administrasi (Magang)",
     "Membangun website pengarsipan dokumen internal bagian Kesekretariatan, menyusun dokumen "
     "dari data karyawan kontrak hingga notulen rapat, serta bekerja sama dalam tim pada acara besar dinas."),
]

for i, (period, company, role, desc) in enumerate(JOBS):
    is_now = i == 0
    lines = wrap(desc, "Body", 9.0, W - 2 * M - 34)
    bh = 34 + len(lines) * 13.6 + 12
    top = y
    # garis kiri
    c.setStrokeColor(LINE)
    c.setLineWidth(0.6)
    c.line(M + 3.2, top - bh + 6, M + 3.2, top + 2)
    c.setFillColor(AMBER if is_now else HexColor("#CFC9BB"))
    c.circle(M + 3.2, top - 3, 3.2 if is_now else 2.6, stroke=0, fill=1)

    x = M + 18
    label(period, x, top - 1, size=6.6, color=AMBER_DEEP if is_now else HexColor("#A39D90"), track=1.2)
    c.setFont("DispS", 11.6)
    c.setFillColor(INK)
    c.drawString(x, top - 16, role)
    c.setFont("BodyS", 8.8)
    c.setFillColor(AMBER_DEEP)
    c.drawString(x, top - 29, company)
    yy = top - 44
    c.setFont("Body", 9.0)
    c.setFillColor(GREY)
    for ln in lines:
        c.drawString(x, yy, ln)
        yy -= 13.6
    y = top - bh - 10

# catatan bawah
y -= 2
c.setStrokeColor(LINE)
c.setLineWidth(0.6)
c.line(M, y, W - M, y)
y -= 14
para("Ketersediaan: terbuka untuk posisi penuh waktu dan proyek strategis. "
     "Portofolio lengkap beserta bukti hasil kampanye tersedia di reynaldasyalwa.github.io.",
     M, y, W - 2 * M, size=8, color=HexColor("#A39D90"))
y -= 26

# Ringkasan dampak yang bisa diukur — semua angka dari data portofolio
label("DAMPAK YANG BISA DIUKUR", M, y, size=6.8, color=HexColor("#A39D90"), track=1.5)
y -= 12
IMPACT = [
    (f"{META['all']['campaigns']}", "Kampanye Meta Ads", "dijalankan untuk dua brand sepanjang 2025–2026"),
    (str(tot["deals"]), "Deal closing", f"senilai {juta(tot['revenue'])} dengan blended ROAS {str(tot['roas']).replace('.', ',')}x"),
    ("35", "Materi kampanye", "22 flyer dan 13 video promosi yang saya rancang sendiri"),
]
iw = (W - 2 * M - 2 * 8) / 3
for i, (num, head, sub) in enumerate(IMPACT):
    x = M + i * (iw + 8)
    card(x, y - 56, iw, 56, fill=HexColor("#FFFFFF"), shadow=True)
    c.setFont("DispB", 15)
    c.setFillColor(AMBER_DEEP)
    c.drawString(x + 12, y - 22, num)
    c.setFont("BodyS", 7.6)
    c.setFillColor(INK)
    c.drawString(x + 12, y - 35, head)
    c.setFont("Body", 6.9)
    c.setFillColor(GREY)
    ty = y - 46
    for ln in wrap(sub, "Body", 6.9, iw - 24)[:2]:
        c.drawString(x + 12, ty, ln)
        ty -= 8.6
footer()
c.showPage()

# ══════════════════════════════════════════════════════════════════════
# HALAMAN 4 — HASIL DIGITAL MARKETING
# ══════════════════════════════════════════════════════════════════════
c.setFillColor(CREAM)
c.rect(0, 0, W, H, stroke=0, fill=1)

y = H - 62
label("03", M, y, size=7.4, color=AMBER_DEEP, track=1.8)
y -= 22
c.setFont("Disp", 24)
c.setFillColor(INK)
c.drawString(M, y, "Hasil Kinerja Digital Marketing")
y -= 18
para("Semua angka belanja bersumber dari Meta Ads Manager; omzet dari rekap closing 2025–2026.",
     M, y, W - 2 * M, size=8.2, color=HexColor("#A39D90"))
y -= 20

# 4 kartu angka utama
bw = (W - 2 * M - 3 * 8) / 4
stat_block(M, y, bw, str(tot["deals"]), "Deal closing")
stat_block(M + (bw + 8), y, bw, juta(tot["revenue"]), "Omzet closing")
stat_block(M + 2 * (bw + 8), y, bw, f"{str(tot['roas']).replace('.', ',')}x", "Blended ROAS", amber=True)
stat_block(M + 3 * (bw + 8), y, bw, rupiah(tot["ad_spend"]), "Total belanja iklan", dark=True)
y -= 56 + 12

# rincian per periode
label("RINCIAN PER TAHUN", M, y, size=6.8, color=HexColor("#A39D90"), track=1.5)
y -= 12

rows = [
    ("Semua (2025–2026)", PER["all"]),
    ("2025", PER["2025"]),
    ("2026", PER["2026"]),
]
th = 20
card(M, y - th - 1, W - 2 * M, th + 1, fill=HexColor("#F0EBE0"), stroke=None, radius=6)
heads = [("PERIODE", M + 12, "l"), ("DEAL", M + 150, "r"),
         ("OMZET", M + 268, "r"), ("BELANJA IKLAN", M + 384, "r"), ("ROAS", W - M - 12, "r")]
c.setFont("BodyB", 6.2)
c.setFillColor(HexColor("#A39D90"))
for t, x, al in heads:
    if al == "r":
        c.drawRightString(x, y - 13.5, t)
    else:
        c.drawString(x, y - 13.5, t)
y -= th + 1

for i, (name, p) in enumerate(rows):
    rh = 21
    if i % 2 == 0:
        c.setFillColor(HexColor("#FFFFFF"))
        c.rect(M, y - rh, W - 2 * M, rh, stroke=0, fill=1)
    c.setFont("BodyS" if i == 0 else "Body", 8.4)
    c.setFillColor(INK if i == 0 else GREY)
    c.drawString(M + 12, y - 14, name)
    c.setFont("BodyM", 8.4)
    c.setFillColor(INK)
    c.drawRightString(M + 150, y - 14, str(p["deals"]))
    c.drawRightString(M + 268, y - 14, juta(p["revenue"]))
    c.drawRightString(M + 384, y - 14, rupiah(p["ad_spend"]))
    c.setFont("BodyB", 8.4)
    c.setFillColor(AMBER_DEEP)
    c.drawRightString(W - M - 12, y - 14, f"{str(p['roas']).replace('.', ',')}x")
    y -= rh
y -= 14

# funnel metrik iklan
label("METRIK IKLAN (SEMUA PERIODE)", M, y, size=6.8, color=HexColor("#A39D90"), track=1.5)
y -= 12
mm = [
    (f"{META['all']['campaigns']}", "kampanye"),
    (f"{META['all']['chats']:,}".replace(",", "."), "chat masuk"),
    (f"{META['all']['reach']:,}".replace(",", "."), "jangkauan"),
    (f"{META['all']['impressions']:,}".replace(",", "."), "impresi"),
    (rupiah(META["all"]["cost_per_chat"]), "biaya per chat"),
    (rupiah(META["all"]["best_cpr"]), "CPR terendah"),
]
mw = (W - 2 * M - 5 * 6) / 6
for i, (v, k) in enumerate(mm):
    x = M + i * (mw + 6)
    card(x, y - 40, mw, 40, fill=HexColor("#FFFFFF"), shadow=True)
    c.setFont("DispB", 10.4)
    c.setFillColor(INK)
    c.drawString(x + 8, y - 18, v)
    c.setFont("Body", 6.6)
    c.setFillColor(HexColor("#A39D90"))
    c.drawString(x + 8, y - 30, k)
y -= 40 + 14

# dua brand
label("DUA BRAND, DUA PENDEKATAN", M, y, size=6.8, color=HexColor("#A39D90"), track=1.5)
y -= 12
BR = [
    ("NSM International Cert", "B2B · Institusi",
     "Sertifikasi ISO untuk perusahaan & yayasan. Audiens pengambil keputusan yang butuh kredibilitas dan harga jelas.",
     f"{ISO['deals']} deal · {juta(ISO['revenue'])} · {str(ISO['roas']).replace('.', ',')}x ROAS", AMBER),
    ("Iwash Indonesia", "B2C · Rumah tangga",
     "Deep cleaning sofa, kasur, dan karpet. Harga masuk Rp 50.000 dengan diskon 14–15%.",
     f"{IWASH['deals']} deal · {juta(IWASH['revenue'])} · {str(IWASH['roas']).replace('.', ',')}x ROAS", SAGE),
]
bw2 = (W - 2 * M - 10) / 2
for i, (name, tag, desc, stat, color) in enumerate(BR):
    x = M + i * (bw2 + 10)
    card(x, y - 92, bw2, 92, fill=HexColor("#FFFFFF"), shadow=True)
    c.setFillColor(color)
    c.circle(x + 16, y - 16, 2.4, stroke=0, fill=1)
    c.setFont("DispS", 10)
    c.setFillColor(INK)
    c.drawString(x + 24, y - 19, name)
    c.setFont("BodyM", 6.4)
    c.setFillColor(HexColor("#A39D90"))
    c.drawString(x + 24, y - 29, tag.upper())
    yy = y - 45
    c.setFont("Body", 7.8)
    c.setFillColor(GREY)
    for ln in wrap(desc, "Body", 7.8, bw2 - 24)[:2]:
        c.drawString(x + 12, yy, ln)
        yy -= 10.6
    c.setFont("BodyB", 7.6)
    c.setFillColor(color)
    c.drawString(x + 12, y - 82, stat)
y -= 92 + 16
y = para("ROAS per brand dihitung dari belanja kampanye masing-masing brand. Angka total belanja di atas "
         "mencakup seluruh kampanye NSM di Meta Ads Manager.",
         M, y, W - 2 * M, size=6.8, leading=9.6, color=HexColor("#A39D90")) - 8

# bukti ads manager
label("BUKTI — SCREENSHOT META ADS MANAGER", M, y, size=6.8, color=HexColor("#A39D90"), track=1.5)
y -= 10
proofs = [
    ("metaads_03_jan_apr2025.webp", "Jan–Apr 2025"),
    ("metaads_02_sep2025_mei2025.webp", "Mei–Sep 2025"),
    ("metaads_01_mei2026.webp", "Mar–Mei 2026"),
    ("metaads_06_jun_nov_2026.webp", "Jun–Nov 2026"),
]
pw = (W - 2 * M - 3 * 8) / 4
ph = 74
for i, (f, cap) in enumerate(proofs):
    p = PROOF / f
    if not p.exists():
        continue
    x = M + i * (pw + 8)
    c.setFillColor(HexColor("#1C1B19"))
    c.roundRect(x, y - ph, pw, ph, 6, stroke=0, fill=1)
    try:
        image_cover(p, x + 3, y - ph + 3, pw - 6, ph - 6, radius=4)
    except Exception:
        pass
    c.setFont("BodyM", 6.2)
    c.setFillColor(HexColor("#A39D90"))
    c.drawString(x, y - ph - 10, cap)
footer()
c.showPage()

# ══════════════════════════════════════════════════════════════════════
# HALAMAN 5 — ADMINISTRASI TEKNIS
# ══════════════════════════════════════════════════════════════════════
c.setFillColor(CREAM)
c.rect(0, 0, W, H, stroke=0, fill=1)

y = H - 62
label("04", M, y, size=7.4, color=AMBER_DEEP, track=1.8)
y -= 22
c.setFont("Disp", 24)
c.setFillColor(INK)
c.drawString(M, y, "Hasil Kinerja Administrasi Teknis")
y -= 18
para("Alur kerja dari dokumen pertama masuk sampai sertifikat disetujui badan akreditasi Inggris (IASCB).",
     M, y, W - 2 * M, size=8.2, color=HexColor("#A39D90"))
y -= 24

STEPS = [
    ("Mengolah data klien", "Data perusahaan, PIC, dan kebutuhan sertifikasi menjadi rekap Excel yang rapi sebagai satu sumber data."),
    ("Menyusun agreement", "Draf kerja sama dari Microsoft Word sesuai lingkup dan nilai sertifikasi yang disepakati."),
    ("Memeriksa berkas", "Form biodata pelanggan, NIB, dan dokumen legalitas perusahaan."),
    ("Membuat CPI", "Client Profile Information dalam format Word berbahasa Inggris sebagai permohonan resmi."),
    ("Mengajukan ke QA", "CPI beserta Req Audit Report dari auditor diajukan ke QA Koordinator sebelum sertifikat dicetak."),
    ("Mengawal sampai approved", "Submission dikawal hingga mendapat approved dari IASCB. Sertifikat dan laporan audit dipastikan sampai ke klien."),
]
c2w = (W - 2 * M - 10) / 2
for i, (title, desc) in enumerate(STEPS):
    col, row = i % 2, i // 2
    x = M + col * (c2w + 10)
    yy = y - row * 62
    card(x, yy - 54, c2w, 54, fill=HexColor("#FFFFFF"), shadow=True)
    c.setFont("DispB", 9)
    c.setFillColor(AMBER_DEEP)
    c.drawString(x + 12, yy - 17, f"{i + 1:02d}")
    c.setFont("DispS", 8.8)
    c.setFillColor(INK)
    c.drawString(x + 32, yy - 17, title)
    c.setFont("Body", 7.6)
    c.setFillColor(GREY)
    ty = yy - 30
    for ln in wrap(desc, "Body", 7.6, c2w - 26)[:2]:
        c.drawString(x + 12, ty, ln)
        ty -= 10.2
y -= 3 * 62 + 12

# Rekap klien sertifikasi — tabel nyata dari data closing (bukan screenshot contoh)
label("REKAP KLIEN SERTIFIKASI", M, y, size=6.8, color=HexColor("#A39D90"), track=1.5)
y -= 10

groups = []
for d in ISO["deals_list"]:
    last = groups[-1] if groups else None
    if last and last["period"] == d["period"]:
        last["rows"].append(d)
        last["total"] += d["deal_value"]
    else:
        groups.append({"period": d["period"], "label": d["month_label"],
                       "rows": [d], "total": d["deal_value"]})

th = 18
card(M, y - th - 1, W - 2 * M, th + 1, fill=HexColor("#F0EBE0"), stroke=None, radius=5)
for txt, xx, al in (("BULAN", M + 10, "l"), ("KLIEN", M + 96, "l"),
                    ("LAYANAN", M + 250, "l"), ("NILAI", W - M - 10, "r")):
    c.setFont("BodyB", 6.2)
    c.setFillColor(HexColor("#A39D90"))
    (c.drawRightString if al == "r" else c.drawString)(xx, y - 12, txt)
y -= th + 1

for gi, g in enumerate(groups):
    rh = 14.5
    c.setFillColor(HexColor("#F7F2E6"))
    c.rect(M, y - rh, W - 2 * M, rh, stroke=0, fill=1)
    c.setFont("BodyS", 7.2)
    c.setFillColor(AMBER_DEEP)
    c.drawString(M + 10, y - 10, g["label"].upper())
    c.setFont("Body", 6.8)
    c.setFillColor(HexColor("#A39D90"))
    c.drawString(M + 96, y - 10, f"{len(g['rows'])} klien")
    c.setFont("BodyM", 7.2)
    c.setFillColor(INK)
    c.drawRightString(W - M - 10, y - 10, rupiah(g["total"]))
    y -= rh
    for row in g["rows"]:
        c.setFillColor(HexColor("#FFFFFF") if gi % 2 == 0 else HexColor("#FCFAF5"))
        c.rect(M, y - rh, W - 2 * M, rh, stroke=0, fill=1)
        c.setFont("Body", 7.0)
        c.setFillColor(HexColor("#4A463E"))
        nm = row.get("client_full_masked") or row["client"]
        # kolom KLIEN lebarnya 154pt (x 96..250); potong dengan elipsis
        maxw = 148
        if pdfmetrics.stringWidth(nm, "Body", 7.0) > maxw:
            while nm and pdfmetrics.stringWidth(nm + "…", "Body", 7.0) > maxw:
                nm = nm[:-1]
            nm = nm.rstrip() + "…"
        c.drawString(M + 96, y - 10, nm)
        c.setFont("Body", 6.8)
        c.setFillColor(HexColor("#8A8478"))
        c.drawString(M + 250, y - 10, row["service"][:38])
        c.setFont("BodyM", 6.9)
        c.setFillColor(HexColor("#6B675E"))
        c.drawRightString(W - M - 10, y - 10, rupiah(row["deal_value"]))
        y -= rh

# total
c.setStrokeColor(LINE)
c.setLineWidth(0.6)
c.line(M, y, W - M, y)
c.setFont("BodyB", 7.2)
c.setFillColor(INK)
c.drawString(M + 10, y - 11, "TOTAL")
c.drawRightString(W - M - 10, y - 11, rupiah(ISO["revenue"]))
y -= 18

c.setFont("Body", 6.4)
c.setFillColor(HexColor("#A39D90"))
for ln in wrap("Nama konsumen disamarkan; nama perusahaan dan yayasan ditampilkan. Nomor kontak "
               "tidak dipublikasikan. Detail per dokumen (form biodata, NIB, CPI) bersifat internal.",
               "Body", 6.4, W - 2 * M):
    c.drawString(M, y, ln)
    y -= 8.6

footer()
c.showPage()

# ══════════════════════════════════════════════════════════════════════
# HALAMAN 6 — KARYA & PENUTUP
# ══════════════════════════════════════════════════════════════════════
c.setFillColor(CREAM)
c.rect(0, 0, W, H, stroke=0, fill=1)

y = H - 62
label("05", M, y, size=7.4, color=AMBER_DEEP, track=1.8)
y -= 22
c.setFont("Disp", 24)
c.setFillColor(INK)
c.drawString(M, y, "Karya — Flyer & Video Kampanye")
y -= 18
para("Materi promosi yang saya rancang sendiri dan dipakai langsung sebagai materi kampanye Meta Ads untuk dua brand.",
     M, y, W - 2 * M, size=8.2, color=HexColor("#A39D90"))
y -= 24

FLYERS = [
    ("01_nsm_midyear_sale.webp", "NSM · Mid Year Sale"),
    ("02_nsm_dapur_mbg_iso.webp", "NSM · Dapur MBG"),
    ("03_nsm_endyear_sale_12pct.webp", "NSM · End Year Sale"),
    ("10_nsm_lebaran_2025.webp", "NSM · Lebaran 2025"),
    ("01_iwash_valentine_14pct_feb2025.webp", "IWASH · Valentine"),
    ("02_iwash_ramadhan_mar2025.webp", "IWASH · Ramadhan"),
    ("05_iwash_diskon15_batik.webp", "IWASH · Diskon 15%"),
    ("04_iwash_why_choose_us.webp", "IWASH · Why Choose Us"),
]
cols, gap = 4, 8
fw = (W - 2 * M - (cols - 1) * gap) / cols
fh = fw * 1.25
for i, (f, cap) in enumerate(FLYERS):
    p = FLY / f
    if not p.exists():
        continue
    col, row = i % cols, i // cols
    x = M + col * (fw + gap)
    yy = y - row * (fh + 20)
    try:
        image_fit(p, x, yy - fh, fw, fh, radius=5, bg=HexColor("#EDE8DC"))
    except Exception:
        continue
    c.setFont("BodyM", 6.6)
    c.setFillColor(HexColor("#A39D90"))
    c.drawString(x, yy - fh - 10, cap)
y -= 2 * (fh + 20) + 8

# video + jumlah karya
vcard_h = 62
card(M, y - vcard_h, W - 2 * M, vcard_h, fill=INK, stroke=None, radius=9)
c.setFont("DispS", 10)
c.setFillColor(HexColor("#FFFFFF"))
c.drawString(M + 16, y - 22, "Video promosi & flyer")
c.setFont("Body", 8)
c.setFillColor(Color(1, 1, 1, 0.55))
c.drawString(M + 16, y - 36, "13 video promosi (Reels/TikTok) dan 22 flyer kampanye untuk NSM & IWASH,")
c.drawString(M + 16, y - 47, "seluruhnya tersedia untuk ditonton di halaman hasil kinerja digital marketing.")
c.setFont("DispB", 22)
c.setFillColor(AMBER)
c.drawRightString(W - M - 16, y - 30, "35")
c.setFont("BodyM", 6.4)
c.setFillColor(Color(1, 1, 1, 0.45))
c.drawRightString(W - M - 16, y - 44, "MATERI KAMPANYE")
y -= vcard_h + 18

# penutup
c.setStrokeColor(LINE)
c.setLineWidth(0.6)
c.line(M, y, W - M, y)
y -= 22

c.setFont("Disp", 17)
c.setFillColor(INK)
c.drawString(M, y, "Mari bekerja sama.")
y -= 16
para("Terbuka untuk posisi penuh waktu, proyek kampanye, maupun kolaborasi desain.",
     M, y, W - 2 * M, size=8.6)
y -= 18

final = [
    ("Email", "vonnasyalwareynalda@gmail.com"),
    ("WhatsApp", "+62 895 3654 90053"),
    ("LinkedIn", "linkedin.com/in/reynalda-vonna-syalwa"),
    ("Portofolio", "reynaldasyalwa.github.io"),
]
for k, v in final:
    c.setFont("BodyM", 7)
    c.setFillColor(HexColor("#A39D90"))
    c.drawString(M, y, k.upper())
    c.setFont("BodyS", 9)
    c.setFillColor(INK)
    c.drawString(M + 70, y, v)
    y -= 15

c.setFont("Body", 6.8)
c.setFillColor(HexColor("#C0BAAC"))
c.drawCentredString(W / 2, 30,
    "Reynalda Vonna Syalwa · Portofolio 2025–2026 · Angka belanja bersumber dari Meta Ads Manager")
c.showPage()

c.save()
print("PDF dibuat:", ROOT / "Portofolio-Reynalda-Vonna-Syalwa.pdf")
