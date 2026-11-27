@echo off
REM ============================================================
REM  build_exe.bat — Dong goi stock_tool.py thanh file .exe
REM  Chay file nay tren Windows (nhap dup chuot 2 lan).
REM  Yeu cau: may da cai Python 3.10+ (python.org).
REM  Ket qua: file stock_tool.exe nam trong thu muc dist\
REM  Khong can chay file nay neu ban chi dung file .py.
REM ============================================================

echo Dang cai PyInstaller...
pip install pyinstaller

echo.
echo Dang dong goi stock_tool.py thanh file .exe...
pyinstaller --onefile --noconsole stock_tool.py

echo.
echo XONG! File .exe nam o: dist\stock_tool.exe
echo Bam phim bat ky de thoat.
pause >nul
