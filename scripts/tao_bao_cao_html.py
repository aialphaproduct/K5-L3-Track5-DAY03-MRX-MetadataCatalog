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
<title>K&#7871;t qu&#7843; pipeline CaseCo</title>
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
<h1>K&#7871;t qu&#7843; pipeline CaseCo</h1>
<p>Sinh t&#7915; <code>caseco.sqlite</code> b&#7903;i <code>scripts/tao_bao_cao_html.py</code>. D&ograve;ng &#273;&#7887; l&agrave; tu&#7847;n c&oacute; l&#7895;i &#273;&#417;n v&#7883;.</p>

<h2>Doanh thu theo tu&#7847;n</h2>
<table>
  <tr><th>Tu&#7847;n b&#7855;t &#273;&#7847;u</th><th>K&ecirc;nh</th><th>S&#7889; chuy&#7871;n</th><th>Doanh thu (VND)</th><th>So tu&#7847;n tr&#432;&#7899;c</th></tr>
{tr_doanh}
</table>

<div class="verdict">
  <div class="v grn">Gi&#7843;m th&#7853;t &mdash; dao &#273;&#7897;ng th&#7883; tr&#432;&#7901;ng<b>doanh_nghiep</b><span>Gi&#7843;m do &#273;&#417;n h&agrave;ng th&#7921;c t&#7871;, &#273;&#417;n v&#7883; &#273;&#7873;u <code>VND</code>, kh&ocirc;ng b&#7845;t th&#432;&#7901;ng.</span></div>
  <div class="v red">Gi&#7843;m gi&#7843; &mdash; l&#7895;i d&#7919; li&#7879;u<b>doi_tac</b><span>Tu&#7847;n c&oacute; d&ograve;ng m&agrave;u &#273;&#7887;: giao d&#7883;ch d&ugrave;ng <code>don_vi=&#39;nghin_VND&#39;</code>, s&#7889; ti&#7873;n b&#7883; t&iacute;nh nh&#7887; h&#417;n 1.000 l&#7847;n.</span></div>
</div>

<h2>Ph&acirc;n b&#7893; ng&acirc;n s&aacute;ch Marketing</h2>
<table>
  <tr><th>Tu&#7847;n</th><th>K&ecirc;nh</th><th>Doanh thu (VND)</th><th>T&#7927; l&#7879; ng&acirc;n s&aacute;ch</th></tr>
{tr_ns}
</table>

<h2>&#272;&#432;&#7901;ng &#273;i d&#7919; li&#7879;u (lineage) &mdash; click v&agrave;o t&#7915;ng &ocirc; &#273;&#7875; xem chi ti&#7871;t</h2>
<div class="flow">
  <div class="fn" onclick="show('d0')">thanh_toan<br><small>ngu&#7891;n</small></div><span class="fa">&#8594;</span>
  <div class="fn" onclick="show('d1')">stg_thanh_toan</div><span class="fa">&#8594;</span>
  <div class="fn hot" onclick="show('d2')">doanh_thu_theo_kenh &#9888;</div><span class="fa">&#8594;</span>
  <div class="fn bad" onclick="show('d3')">dashboard_doanh_thu</div><span class="fa">&#8594;</span>
  <div class="fn bad" onclick="show('d4')">phan_bo_ngan_sach</div>
</div>

<div class="detail" id="d0">
  <div class="dtag ok">OK &mdash; ngu&#7891;n d&#7919; li&#7879;u g&#7889;c</div>
  <b>thanh_toan</b>
  <p>Ch&#7913;a d&#7919; li&#7879;u th&ocirc;: m&#7895;i chuy&#7871;n xe c&oacute; 1 b&#7843;n ghi thanh to&aacute;n. C&oacute; c&#7897;t <code>so_tien</code> v&agrave; <code>don_vi</code> (VND ho&#7863;c nghin_VND). B&#7843;ng n&agrave;y kh&ocirc;ng t&iacute;nh to&aacute;n g&igrave; &mdash; ch&#7881; l&#432;u s&#7921; ki&#7879;n.</p>
  <p>V&#7845;n &#273;&#7873;: 67 giao d&#7883;ch trong tu&#7847;n 23/11 c&oacute; <code>don_vi = &#39;nghin_VND&#39;</code>. &#272;&acirc;y l&agrave; ngu&#7891;n g&#7889;c l&#7895;i nh&#432;ng l&#7895;i ch&#432;a ph&aacute;t hi&#7879;n &#7903; &#273;&acirc;y.</p>
  <table><tr><th>chuyen_id</th><th>so_tien</th><th>don_vi</th><th>trang_thai</th></tr>
  <tr><td>CD004201</td><td>102</td><td class="bad-cell">nghin_VND &#9888;</td><td>thanh_cong</td></tr>
  <tr><td>CD004205</td><td>1.250.000</td><td>VND</td><td>thanh_cong</td></tr></table>
</div>

<div class="detail" id="d1">
  <div class="dtag ok">OK &mdash; b&#432;&#7899;c l&agrave;m s&#7841;ch</div>
  <b>stg_thanh_toan</b>
  <p>L&#7885;c ch&#7881; l&#7845;y giao d&#7883;ch <code>thanh_cong</code>, lo&#7841;i <code>hoan_tien</code> trong 7 ng&agrave;y. Kh&ocirc;ng t&iacute;nh t&#7893;ng, kh&ocirc;ng quy &#273;&#7893;i &#273;&#417;n v&#7883; &mdash; sao ch&eacute;p nguy&ecirc;n <code>so_tien</code> v&agrave; <code>don_vi</code> t&#7915; thanh_toan.</p>
  <p>V&igrave; ch&#7881; sao ch&eacute;p, s&#7889; sai 102 (&#273;ang l&agrave; 102.000) &#273;i qua b&#432;&#7899;c n&agrave;y nguy&ecirc;n v&#7865;n. L&#7895;i v&#7851;n ch&#432;a l&#7897;.</p>
</div>

<div class="detail" id="d2">
  <div class="dtag err">L&#7892;I PH&#193;T SINH T&#7840;I &#272;&#194;Y</div>
  <b>doanh_thu_theo_kenh</b>
  <p>&#272;&acirc;y l&agrave; b&#432;&#7899;c &#273;&#7847;u ti&ecirc;n c&#7897;ng t&#7893;ng ti&#7873;n. File <code>du-lieu/sql/03_doanh_thu_theo_kenh.sql</code> vi&#7871;t:</p>
  <pre>COALESCE(SUM(t.so_tien), 0) AS doanh_thu_vnd</pre>
  <p>C&#7897;ng th&#7859;ng <code>so_tien</code> c&#7911;a m&#7885;i h&agrave;ng m&agrave; kh&ocirc;ng nh&igrave;n <code>don_vi</code>. S&#7889; 102 (th&#7921;c ra 102.000) b&#7883; c&#7897;ng nh&#432; s&#7889; 102. To&agrave;n b&#7897; 67 giao d&#7883;ch sai g&#7889;p v&agrave;o l&agrave;m doanh thu doi_tac tu&#7847;n 23/11 th&#7845;p gi&#7843; 18,9%.</p>
  <p>S&#7917;a: <code>SUM(CASE WHEN don_vi=&#39;nghin_VND&#39; THEN so_tien*1000 ELSE so_tien END)</code></p>
</div>

<div class="detail" id="d3">
  <div class="dtag err">B&#7882; &#7842;NH H&#431;&#7897;NG &mdash; hi&#7875;n th&#7883; s&#7889; sai</div>
  <b>dashboard_doanh_thu</b>
  <p>&#272;&#7885;c s&#7889; t&#7893;ng t&#7915; <code>doanh_thu_theo_kenh</code> &#273;&#7875; hi&#7875;n th&#7883; tr&ecirc;n m&agrave;n h&igrave;nh ban &#273;i&#7873;u h&agrave;nh. V&igrave; s&#7889; &#273;&#7847;u v&agrave;o &#273;&atilde; sai, dashboard hi&#7875;n th&#7883; doi_tac gi&#7843;m 18,9% trong khi th&#7921;c t&#7871; kh&ocirc;ng gi&#7843;m.</p>
  <p>&#272;&acirc;y l&agrave; m&agrave;n h&igrave;nh ban &#273;i&#7873;u h&agrave;nh &#273;&#7885;c h&agrave;ng ng&agrave;y &#273;&#7875; ra quy&#7871;t &#273;&#7883;nh.</p>
</div>

<div class="detail" id="d4">
  <div class="dtag err">B&#7882; &#7842;NH H&#431;&#7897;NG &mdash; ng&acirc;n s&aacute;ch sai</div>
  <b>phan_bo_ngan_sach</b>
  <p>T&iacute;nh t&#7927; l&#7879; ng&acirc;n s&aacute;ch Marketing tu&#7847;n t&#7899;i theo doanh thu t&#7915;ng k&ecirc;nh. V&igrave; doanh thu doi_tac b&#7883; t&iacute;nh th&#7845;p gi&#7843;, k&ecirc;nh n&agrave;y &#273;&#432;&#7907;c ph&acirc;n b&#7893; 21,4% ng&acirc;n s&aacute;ch thay v&igrave; con s&#7889; th&#7921;c cao h&#417;n.</p>
  <p>Quy&#7871;t &#273;&#7883;nh sai: Marketing c&oacute; th&#7875; c&#7855;t ng&acirc;n s&aacute;ch k&ecirc;nh doi_tac v&igrave; ngh&#297; n&oacute; &#273;ang y&#7871;u, trong khi th&#7921;c ra n&oacute; v&#7851;n t&#7889;t.</p>
</div>

<script>
function show(id) {{
  document.querySelectorAll('.detail').forEach(el => el.style.display = 'none');
  const el = document.getElementById(id);
  el.style.display = 'block';
  el.scrollIntoView({{behavior:'smooth', block:'nearest'}});
}}
</script>

<h2>B&#7857;ng ch&#7913;ng l&#7895;i don_vi</h2>
<table>
  <tr><th>Ng&agrave;y</th><th>S&#7889; giao d&#7883;ch l&#7895;i</th><th>T&#7893;ng so_tien (ch&#432;a quy &#273;&#7893;i)</th></tr>
{tr_loi}
</table>
<h2>Giao d&#7883;ch m&#7851;u</h2>
<table>
  <tr><th>chuyen_id</th><th>Ng&agrave;y</th><th>so_tien</th><th>don_vi</th></tr>
{tr_mau}
</table>
<div class="box">S&#7917;a: <code>SUM(CASE WHEN don_vi=&#39;nghin_VND&#39; THEN so_tien*1000 ELSE so_tien END)</code> trong <code>03_doanh_thu_theo_kenh.sql</code>.</div>
</body>
</html>
"""
    OUT.write_text(html, encoding="utf-8")
    print(f"Da ghi {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
