@echo off
cd /d c:\Users\asus\.openclaw\workspace\Skat
D:\Anaconda\python.exe -c "from skat.api.main import app; import uvicorn; uvicorn.run(app, host='127.0.0.1', port=8002)"
pause
