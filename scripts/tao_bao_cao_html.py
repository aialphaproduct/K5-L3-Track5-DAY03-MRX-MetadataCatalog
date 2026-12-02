#!/usr/bin/env python3
"""Tao bao cao HTML tu SQLite ket qua pipeline.

    python scripts/tao_bao_cao_html.py

1. Doc du-lieu/ket-qua/caseco.sqlite (chay chay_pipeline.py truoc).
2. Xuat du-lieu/ket-qua/ket-qua.html: bang doanh thu theo tuan,
   phan bo ngan sach, so do lineage va bang chung cu loi don_vi.
"""
from __future__ import annotations

import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "du-lieu" / "ket-qua" / "caseco.sqlite"
OUT = ROOT / "du-lieu" / "ket-qua" / "ket-qua.html"


def so(n) -> str:
    return f"{int(n):,}".replace(",", ".")


def pct(x) -> str:
    if x is None:
        return ""
    s = f"{abs(x):.1f}".replace(".", ",")
    return ("+" if x >= 0 else "&#8722;") + s + "%"


def main() -> int:
    if not DB.exists():
        print("Chua co caseco.sqlite -- chay: python scripts/chay_pipeline.py")
        return 1
    con = sqlite3.connect(DB)

    rows = list(con.execute(
        "SELECT tuan_bat_dau, kenh, so_chuyen, doanh_thu_vnd, thay_doi_pct "
        "FROM dashboard_doanh_thu ORDER BY kenh, tuan_bat_dau"))
    ngan_sach = list(con.execute(
        "SELECT tuan_bat_dau, kenh, doanh_thu_vnd, ty_le_ngan_sach_pct "
        "FROM phan_bo_ngan_sach ORDER BY kenh"))
    loi = list(con.execute(
        "SELECT substr(thanh_toan_luc,1,10) tuan, COUNT(*), SUM(so_tien) FROM thanh_toan "
        "WHERE don_vi != 'VND' GROUP BY tuan"))
    mau = list(con.execute(
        "SELECT chuyen_id, substr(thanh_toan_luc,1,10), so_tien, don_vi FROM thanh_toan "
        "WHERE don_vi != 'VND' LIMIT 3"))
    con.close()

    # tuan loi = tuan bat dau cua ngay co giao dich don_vi sai
    tuan_bat_dau_list = [r[0] for r in rows]
    def tuan_cua(ngay: str) -> str:
        ks = [k for k in tuan_bat_dau_list if k <= ngay]
        return max(ks) if ks else ngay
    tuan_loi = {tuan_cua(t) for t, _, _ in loi}

    def cls(tuan: str, kenh: str) -> str:
        # loi don_vi chi nam tren kenh doi_tac (doi_tac HK02)
        return "bad" if kenh == "doi_tac" and tuan in tuan_loi else ""

    tr_doanh = "\n".join(
        f'      <tr class="{cls(tuan, kenh)}"><td>{tuan}</td><td>{kenh}</td>'
        f"<td>{so(n)}</td><td>{so(dt)}</td><td>{pct(p)}</td></tr>"
        for tuan, kenh, n, dt, p in rows)
    tr_ns = "\n".join(
        f"      <tr><td>{tuan}</td><td>{kenh}</td><td>{so(dt)}</td><td>{p}</td></tr>"
        for tuan, kenh, dt, p in ngan_sach)
    tr_loi = "\n".join(
        f"      <tr><td>{tuan}</td><td>{c}</td><td>{so(s)}</td></tr>"
        for tuan, c, s in loi)
    tr_mau = "\n".join(
        f'      <tr class="bad"><td>{m}</td><td>{t}</td><td>{so(s)}</td><td>{d} &#9888;</td></tr>'
        for m, t, s, d in mau)

    html = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<title>Ket qua pipeline CaseCo</title>
<style>
  body{{font-family:'Segoe UI',system-ui,sans-serif;background:#06080f;color:#f1f5f9;max-width:980px;margin:0 auto;padding:28px 20px}}
  h1{{font-size:22px;margin:0 0 4px}}
  h2{{font-size:15px;margin:26px 0 10px;color:#818cf8;text-transform:uppercase;letter-spacing:.06em}}
  p{{font-size:13px;color:#94a3b8}}
  table{{border-collapse:collapse;width:100%;font-size:13px;margin-bottom:6px}}
  th{{text-align:left;font-size:10px;text-transform:uppercase;letter-spacing:.07em;color:#64748b;padding:7px 10px;border-bottom:1px solid #334155}}
  td{{padding:8px 10px;border-bottom:1px solid rgba(255,255,255,.06);color:#cbd5e1}}
  tr.bad td{{background:rgba(239,68,68,.09);color:#f87171}}
  tr:hover td{{background:rgba(255,255,255,.04)}}
  .verdict{{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:12px 0}}
  .v{{border-radius:12px;padding:14px 16px;border:1px solid rgba(255,255,255,.1)}}
  .v.grn{{border-color:rgba(34,197,94,.4)}} .v.red{{border-color:rgba(239,68,68,.4)}}
  .v b{{display:block;font-size:19px;margin:4px 0}} .v.grn b{{color:#4ade80}} .v.red b{{color:#f87171}}
  .v span{{font-size:12px;color:#94a3b8;line-height:1.5}}
  .flow{{display:flex;align-items:center;flex-wrap:wrap;gap:0;margin:10px 0}}
  .fn{{border:1px solid rgba(255,255,255,.14);border-radius:7px;padding:7px 11px;font-size:11px;font-weight:700;color:#94a3b8}}
  .fn.hot{{border-color:rgba(245,158,11,.6);color:#fbbf24}} .fn.bad{{border-color:rgba(239,68,68,.5);color:#f87171}}
  .fa{{padding:0 5px;color:#475569}}
  .box{{background:rgba(99,102,241,.1);border-left:3px solid rgba(99,102,241,.55);border-radius:0 8px 8px 0;padding:10px 14px;font-size:13px;color:#cbd5e1;margin:14px 0}}
  code{{background:rgba(0,0,0,.4);padding:1px 5px;border-radius:3px;color:#a5b4fc;font-size:12px}}
</style>
</head>
<body>
<h1>Ket qua pipeline CaseCo</h1>
<p>Sinh tu <code>caseco.sqlite</code> boi <code>scripts/tao_bao_cao_html.py</code>. Dong do mau la tuan co loi don vi.</p>

<h2>Doanh thu theo tuan</h2>
<table>
  <tr><th>Tuan</th><th>Ken</th><th>So chuyen</th><th>Doanh thu (VND)</th><th>So tuan truoc</th></tr>
{tr_doanh}
</table>

<div class="verdict">
  <div class="v grn">Giam that &mdash; dao dong thi truong<b>doanh_nghiep</b><span>Giam do don hang thuc te, don vi deu <code>VND</code>, khong bat thuong.</span></div>
  <div class="v red">Giam gia &mdash; loi du lieu<b>doi_tac</b><span>Tuan co dong mau do: giao dich dung <code>don_vi='nghin_VND'</code>, so tien bi tinh nho hon 1.000 lan.</span></div>
</div>

<h2>Phan bo ngan sach Marketing</h2>
<table>
  <tr><th>Tuan</th><th>Ken</th><th>Doanh thu (VND)</th><th>Ty le ngan sach</th></tr>
{tr_ns}
</table>

<h2>Duong di du lieu (lineage)</h2>
<div class="flow">
  <div class="fn">thanh_toan (nguon)</div><span class="fa">&#8594;</span>
  <div class="fn">stg_thanh_toan</div><span class="fa">&#8594;</span>
  <div class="fn hot">doanh_thu_theo_kenh &#9888;</div><span class="fa">&#8594;</span>
  <div class="fn bad">dashboard_doanh_thu</div><span class="fa">&#8594;</span>
  <div class="fn bad">phan_bo_ngan_sach</div>
</div>
<div class="box">Loi phat sinh tai <code>du-lieu/sql/03_doanh_thu_theo_kenh.sql</code>: cong <code>SUM(t.so_tien)</code> khong quy doi <code>nghin_VND</code>. Anh huong 4 bang, cham truc tiep ngan sach Marketing tuan sau.</div>

<h2>Bang chung cu loi don_vi</h2>
<table>
  <tr><th>Tuan</th><th>So giao dich loi</th><th>Tong so_tien (khong quy doi)</th></tr>
{tr_loi}
</table>
<h2>Giao dich mau</h2>
<table>
  <tr><th>Ma giao dich</th><th>Tuan</th><th>so_tien</th><th>don_vi</th></tr>
{tr_mau}
</table>
<div class="box">Sua: <code>SUM(CASE WHEN don_vi='nghin_VND' THEN so_tien*1000 ELSE so_tien END)</code> trong <code>03_doanh_thu_theo_kenh.sql</code>.</div>
</body>
</html>
"""
    OUT.write_text(html, encoding="utf-8")
    print(f"Da ghi {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
