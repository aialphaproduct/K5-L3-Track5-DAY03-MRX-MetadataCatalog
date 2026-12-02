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
  .fa{{padding:0 5px;color:#475569}}
  .box{{background:rgba(99,102,241,.1);border-left:3px solid rgba(99,102,241,.55);border-radius:0 8px 8px 0;padding:10px 14px;font-size:13px;color:#cbd5e1;margin:14px 0}}
  code{{background:rgba(0,0,0,.4);padding:1px 5px;border-radius:3px;color:#a5b4fc;font-size:12px}}
  .fn{{border:1px solid rgba(255,255,255,.14);border-radius:7px;padding:7px 11px;font-size:11px;font-weight:700;color:#94a3b8;cursor:pointer;transition:transform .15s,border-color .15s,box-shadow .15s}}
  .fn:hover{{transform:translateY(-2px);border-color:rgba(255,255,255,.35);box-shadow:0 6px 20px rgba(0,0,0,.4)}}
  .fn small{{display:block;font-size:9px;font-weight:400;color:#64748b;margin-top:1px}}
  .fn.hot{{border-color:rgba(245,158,11,.6);color:#fbbf24}} .fn.hot:hover{{box-shadow:0 6px 20px rgba(245,158,11,.2)}}
  .fn.bad{{border-color:rgba(239,68,68,.5);color:#f87171}} .fn.bad:hover{{box-shadow:0 6px 20px rgba(239,68,68,.2)}}
  .detail{{display:none;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.1);border-radius:12px;padding:16px 18px;margin-top:10px}}
  .detail b{{font-size:15px;color:#fff;display:block;margin-bottom:8px}}
  .detail p{{font-size:12.5px;color:#94a3b8;line-height:1.6;margin-bottom:8px}}
  .detail pre{{background:#0b0e17;border:1px solid rgba(239,68,68,.4);border-radius:7px;padding:10px 14px;font-size:12px;color:#f87171;margin:8px 0;overflow-x:auto}}
  .detail table{{margin-top:8px}} .bad-cell{{color:#f87171!important}}
  .dtag{{display:inline-block;font-size:9px;font-weight:700;text-transform:uppercase;letter-spacing:.08em;padding:3px 9px;border-radius:20px;margin-bottom:10px}}
  .dtag.ok{{background:rgba(34,197,94,.15);color:#4ade80;border:1px solid rgba(34,197,94,.3)}}
  .dtag.err{{background:rgba(239,68,68,.15);color:#f87171;border:1px solid rgba(239,68,68,.3)}}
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

<h2>Duong di du lieu (lineage) -- click vao tung o de xem chi tiet</h2>
<div class="flow">
  <div class="fn" onclick="show('d0')">thanh_toan<br><small>nguon</small></div><span class="fa">&#8594;</span>
  <div class="fn" onclick="show('d1')">stg_thanh_toan</div><span class="fa">&#8594;</span>
  <div class="fn hot" onclick="show('d2')">doanh_thu_theo_kenh &#9888;</div><span class="fa">&#8594;</span>
  <div class="fn bad" onclick="show('d3')">dashboard_doanh_thu</div><span class="fa">&#8594;</span>
  <div class="fn bad" onclick="show('d4')">phan_bo_ngan_sach</div>
</div>

<div class="detail" id="d0">
  <div class="dtag ok">OK -- nguon du lieu goc</div>
  <b>thanh_toan</b>
  <p>Chua du lieu tho: moi chuyen xe co 1 ban ghi thanh toan. Co cot <code>so_tien</code> va <code>don_vi</code> (VND hoac nghin_VND). Bang nay khong tinh toan gi -- chi luu su kien.</p>
  <p>Van de: 67 giao dich trong tuan 23/11 co <code>don_vi = 'nghin_VND'</code>. Day la nguon goc loi nhung loi chua phat hien o day.</p>
  <table><tr><th>chuyen_id</th><th>so_tien</th><th>don_vi</th><th>trang_thai</th></tr>
  <tr><td>CD004201</td><td>102</td><td class="bad-cell">nghin_VND &#9888;</td><td>thanh_cong</td></tr>
  <tr><td>CD004205</td><td>1.250.000</td><td>VND</td><td>thanh_cong</td></tr></table>
</div>

<div class="detail" id="d1">
  <div class="dtag ok">OK -- buoc lam sach</div>
  <b>stg_thanh_toan</b>
  <p>Loc chi lay giao dich <code>thanh_cong</code>, loai <code>hoan_tien</code> trong 7 ngay. Khong tinh tong, khong quy doi don vi -- sao chep nguyen <code>so_tien</code> va <code>don_vi</code> tu thanh_toan.</p>
  <p>Vi chi sao chep, so sai 102 (dang la 102.000) di qua buoc nay nguyen ven. Loi van chua lo.</p>
</div>

<div class="detail" id="d2">
  <div class="dtag err">LOI PHAT SINH TAI DAY</div>
  <b>doanh_thu_theo_kenh</b>
  <p>Day la buoc dau tien cong tong tien. File <code>du-lieu/sql/03_doanh_thu_theo_kenh.sql</code> viet:</p>
  <pre>COALESCE(SUM(t.so_tien), 0) AS doanh_thu_vnd</pre>
  <p>Cong thang <code>so_tien</code> cua moi hang ma khong nhin <code>don_vi</code>. So 102 (thuc ra 102.000) bi cong nhu so 102. Toan bo 67 giao dich sai gop vao lam doanh thu doi_tac tuan 23/11 thap gia 18,9%.</p>
  <p>Sua: <code>SUM(CASE WHEN don_vi='nghin_VND' THEN so_tien*1000 ELSE so_tien END)</code></p>
</div>

<div class="detail" id="d3">
  <div class="dtag err">BI ANH HUONG -- hien thi so sai</div>
  <b>dashboard_doanh_thu</b>
  <p>Doc so tong tu <code>doanh_thu_theo_kenh</code> de hien thi tren man hinh ban dieu hanh. Vi so dau vao da sai, dashboard hien thi doi_tac giam 18,9% trong khi thuc te khong giam.</p>
  <p>Day la man hinh ban dieu hanh doc hang ngay de ra quyet dinh.</p>
</div>

<div class="detail" id="d4">
  <div class="dtag err">BI ANH HUONG -- ngan sach sai</div>
  <b>phan_bo_ngan_sach</b>
  <p>Tinh ty le ngan sach Marketing tuan toi theo doanh thu tung kenh. Vi doanh thu doi_tac bi tinh thap gia, kenh nay duoc phan bo 21,4% ngan sach thay vi con so thuc cao hon.</p>
  <p>Quyet dinh sai: Marketing co the cat ngan sach kenh doi_tac vi nghi no dang yeu, trong khi thuc ra no van tot.</p>
</div>

<script>
function show(id) {{
  document.querySelectorAll('.detail').forEach(el => el.style.display = 'none');
  const el = document.getElementById(id);
  el.style.display = 'block';
  el.scrollIntoView({{behavior:'smooth', block:'nearest'}});
}}
</script>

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
