#!/usr/bin/env python3
"""
Selaraskan tabel rincian kampanye dengan screenshot Ads Manager yang dipakai
sebagai bukti di situs (public/media/proof/*.webp).

Nilai di bawah dibaca langsung dari screenshot, digit per digit:
  metaads_06_jun_nov_2026.webp -> Jun..Nov 2026
  metaads_05_feb_okt_2026.webp -> Okt 2025..Feb 2026 (sudah cocok)
  metaads_01_mei2026.webp      -> Mar..Mei 2026 (sudah cocok, + MBG)
  metaads_02_sep2025_mei2025   -> Mei..Sep 2025 (sudah cocok)
  metaads_03_jan_apr2025.webp  -> Jan..Apr 2025 (sudah cocok)
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "data" / "portfolio_data.json"

# campaign_name -> (amount_spent, reach, impressions, results, cpr, clicks)
FROM_SCREENSHOT = {
    # metaads_06_jun_nov_2026.webp
    "Ads NSM November 2026":  (414_796, 34_929, 39_857, 14, 29_628, 101),
    "Ads NSM Oktober 2026":   (449_098, 16_862, 20_511,  8, 56_137, 141),
    "Ads NSM September 2026": (361_378, 10_690, 13_406, 12, 30_115,  66),
    "Ads NSM Agustus 2026":   (357_477,  6_110,  9_526, 36,  9_930,  86),
    "Ads NSM Juli 2026":      (193_658,  4_372,  6_990, 16, 12_104,  50),
    "Ads NSM Juni 2026":      (158_944,  2_173,  3_575, 10, 15_894,  31),
    # metaads_05_feb_okt_2026.webp
    "Ads NSM Februari 2026":  (267_234,  4_578,  6_541, 25, 10_689,  43),
    "Ads NSM Januari 2026":   (232_577,  4_764,  6_911, 21, 11_075,  30),
    "Ads Desember 2025":      (327_116,  4_744,  7_462, 17, 19_242,  45),
    "Ads November - mbg 2025": (407_602, 12_611, 17_054, 75,  5_435, 166),
    "Ads Oktober 2025":       (352_528,  6_437,  8_000, 13, 27_118,  48),
    # metaads_01_mei2026.webp
    "Ads NSM Mei 2026":       (650_577, 23_831, 26_518, 21, 30_980,  68),
    "Ads NSM Mei 2026 MBG":   ( 36_121,    775,    941, 10,  3_612,  16),
    "Ads NSM April 2026 MBG": (215_311,  5_919,  7_226, 17, 12_665,  37),
    "Ads NSM April 2026":     (222_863,  3_630,  6_058, 15, 14_858,  45),
    "Ads NSM Maret 2026 ISO M...": (140_198, 2_570, 3_418, 10, 14_020, 21),
    # metaads_02_sep2025_mei2025.webp
    "Ads September 2025":     (541_374, 10_242, 13_566, 29, 18_668,  92),
    "Ads NSM Agustus 2025":   (405_406,  5_415,  6_953, 18, 22_523,  53),
    "Ads NSM Juli 2025":      (566_207,  9_790, 14_565, 38, 14_900, 221),
    "Ads NSM Juni 2025":      (511_712,  7_547, 12_591, 41, 12_481, 236),
    "Ads NSM Mei 2025":       (383_510,  6_018,  9_530, 53,  7_236, 364),
    # metaads_03_jan_apr2025.webp
    "Konten Ads April 2025":  (379_770,  7_699, 10_154, 28, 13_563, 128),
    "Konten Ads Promo Lebaran": (370_007, 7_688, 10_499, 22, 16_819,  44),
    "Konten Ads bulan Maret 2025": (318_728, 7_784, 10_503, 22, 14_488, 42),
    "Konten Ads Februari 2025": (270_271, 6_109,  8_110, 12, 22_523,  27),
    "Ads NSM Januari 2025":   (165_450,  3_407,  4_832, 24,  6_894,  87),
}


def _year(c):
    """'April 2026 (MDC/MBG)' -> 2026; 'Promo Lebaran 2025' -> 2025."""
    import re
    m = re.search(r"(20\d{2})", c["period"])
    return int(m.group(1)) if m else None


def recompute_meta(campaigns):
    """Agregat identik dengan cara Ads Manager menjumlahkan kolom."""
    out = {}
    for key, years in (("all", (2025, 2026)), ("2025", (2025,)), ("2026", (2026,))):
        rows = [c for c in campaigns if _year(c) in years]
        spend = sum(c["amount_spent"] for c in rows)
        chats = sum(c["results_messaging"] for c in rows)
        out[key] = {
            "campaigns": len(rows),
            "spend": spend,
            "reach": sum(c["reach"] for c in rows),
            "impressions": sum(c["impressions"] for c in rows),
            "chats": chats,
            "link_clicks": sum(c["link_clicks"] for c in rows),
            "best_cpr": min(c["cost_per_result"] for c in rows),
            "cost_per_chat": round(spend / chats) if chats else 0,
        }
    return out


def main():
    data = json.loads(DATA.read_text())
    campaigns = data["campaigns"]

    changed = []
    for c in campaigns:
        name = c["campaign_name"]
        if name not in FROM_SCREENSHOT:
            continue
        spent, reach, imp, res, cpr, clicks = FROM_SCREENSHOT[name]
        before = (c["amount_spent"], c["reach"], c["impressions"],
                  c["results_messaging"], c["cost_per_result"], c["link_clicks"])
        after = (spent, reach, imp, res, cpr, clicks)
        if before != after:
            changed.append((name, before, after))
        c.update({
            "amount_spent": spent,
            "spent_with_tax": round(spent * 1.11),
            "reach": reach,
            "impressions": imp,
            "results_messaging": res,
            "cost_per_result": cpr,
            "link_clicks": clicks,
        })

    miss = [c["campaign_name"] for c in campaigns if c["campaign_name"] not in FROM_SCREENSHOT]
    data["meta_ads"] = recompute_meta(campaigns)

    # ── guard: jumlah kampanye tetap, CPR konsisten dengan spend/result ─────
    assert len(campaigns) == 27, len(campaigns)
    for c in campaigns:
        calc = round(c["amount_spent"] / c["results_messaging"])
        assert abs(calc - c["cost_per_result"]) <= max(3, c["cost_per_result"] * 0.02), (
            c["campaign_name"], calc, c["cost_per_result"])

    DATA.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")

    print(f"{len(changed)} baris diperbarui:")
    for name, b, a in changed:
        print(f"  {name}")
        print(f"    sebelum: spend={b[0]:,} reach={b[1]:,} imp={b[2]:,} res={b[3]} cpr={b[4]:,} klik={b[5]}")
        print(f"    sesudah: spend={a[0]:,} reach={a[1]:,} imp={a[2]:,} res={a[3]} cpr={a[4]:,} klik={a[5]}")
    if miss:
        print(f"\nTidak ada di screenshot (dibiarkan): {miss}")
    print("\nAgregat baru:")
    for k, v in data["meta_ads"].items():
        print(f"  {k:5s} {v['campaigns']:2d} kampanye | spend Rp {v['spend']:,} | "
              f"{v['chats']} chat | reach {v['reach']:,} | impresi {v['impressions']:,} | "
              f"klik {v['link_clicks']:,} | CPR terbaik {v['best_cpr']:,} | biaya/chat {v['cost_per_chat']:,}")


if __name__ == "__main__":
    main()
