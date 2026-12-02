@echo off
cd /d "%~dp0"
echo === CHAY PIPELINE CASECO ===
python scripts\chay_pipeline.py
if errorlevel 1 goto loi
echo.
echo === TAO BAO CAO HTML ===
python scripts\tao_bao_cao_html.py
if errorlevel 1 goto loi
echo.
echo === LINEAGE: THANH_TOAN ANH HUONG GI ===
python scripts\lineage.py --tac-dong thanh_toan
if errorlevel 1 goto loi
echo.
echo === MO BAO CAO ===
start "" "du-lieu\ket-qua\ket-qua.html"
echo Xong. Neu trinh duyet khong tu mo, mo file: du-lieu\ket-qua\ket-qua.html
pause
exit /b 0

:loi
echo.
echo CO LOI -- xem thong bao phia tren.
pause
exit /b 1
