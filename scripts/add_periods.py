#!/usr/bin/env python3
"""Hitung `periods` dan `meta_ads` di portfolio_data.json.

SATU sumber angka belanja iklan: Meta Ads Manager — tabel `campaigns`, yang
tiap barisnya punya screenshot bukti. Laporan evaluasi bulanan tidak dipakai
lagi karena nominalnya berbeda dari Ads Manager dan dulu tampil berdampingan
sehingga terbaca kontradiktif.

ROAS = omzet closing / belanja iklan Ads Manager.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "data" / "portfolio_data.json"

PERIODS = (("all", (2025, 2026)), ("2025", (2025,)), ("2026", (2026,)))


def year_of(period):
    """'April 2026 (MDC/MBG)' -> 2026; 'Promo Lebaran 2025' -> 2025."""
    m = re.search(r"(20\d{2})", period)
    if not m:
        raise ValueError(f"tidak ada tahun di period: {period!r}")
    return int(m.group(1))


def main():
    d = json.loads(DATA.read_text())
    campaigns = d["campaigns"]
    lines = d["business_lines"]

    periods = {}
    agg = {}

    for key, years in PERIODS:
        deals = revenue = 0
        for line in lines:
            for deal in line["deals_list"]:
                if deal["year"] in years:
                    deals += 1
                    revenue += deal["deal_value"]

        rows = [c for c in campaigns if year_of(c["period"]) in years]
        spend = sum(c["amount_spent"] for c in rows)
        chats = sum(c["results_messaging"] for c in rows)

        periods[key] = {
            "deals": deals,
            "revenue": revenue,
            "ad_spend": spend,
            "roas": round(revenue / spend, 2) if spend else 0,
            "avg_deal_value": round(revenue / deals) if deals else 0,
            "campaigns": len(rows),
        }
        agg[key] = {
            "campaigns": len(rows),
            "spend": spend,
            "reach": sum(c["reach"] for c in rows),
            "impressions": sum(c["impressions"] for c in rows),
            "chats": chats,
            "link_clicks": sum(c["link_clicks"] for c in rows),
            "best_cpr": min(c["cost_per_result"] for c in rows) if rows else 0,
            "cost_per_chat": round(spend / chats) if chats else 0,
        }

    d["periods"] = periods
    d["meta_ads"] = agg

    # ── guard 1: belanja di periods harus identik dengan agregat Ads Manager
    for key in ("all", "2025", "2026"):
        assert periods[key]["ad_spend"] == agg[key]["spend"], (key, periods[key], agg[key])

    # ── guard 2: chart bulanan harus menjumlah ke angka yang sama
    iso_chart = sum(m["ad_spend"] for m in lines[0]["monthly"])
    assert iso_chart == agg["all"]["spend"], (
        "chart bulanan tidak sama dengan Ads Manager", iso_chart, agg["all"]["spend"])

    # ── guard 3: belanja IWASH sudah terpisah di tabel musiman, jangan dobel
    assert all(m["ad_spend"] == 0 for m in lines[1]["monthly"]), (
        "belanja IWASH dobel: muncul di chart bulanan dan tabel musiman")

    # ── guard 4: jumlah kampanye = jumlah baris tabel rincian
    assert len(campaigns) == 26, len(campaigns)

    DATA.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n")

    print("periods (sumber belanja: Meta Ads Manager)")
    for key, v in periods.items():
        print(f"  {key:>4}: {v['deals']:>2} deal | omzet Rp {v['revenue']:>12,} | "
              f"belanja Rp {v['ad_spend']:>9,} | ROAS {v['roas']:>6}x | {v['campaigns']} kampanye")
    print("meta_ads")
    for key, v in agg.items():
        print(f"  {key:>4}: {v['campaigns']:>2} kampanye | {v['chats']:>3} chat | "
              f"{v['reach']:>7,} reach | CPR terbaik Rp {v['best_cpr']:,} | "
              f"biaya/chat Rp {v['cost_per_chat']:,}")
    print("\nguard lolos: periods == meta_ads == chart bulanan")


if __name__ == "__main__":
    main()
