from datetime import datetime

from fastapi import FastAPI
import platform
import socket
app = FastAPI()


@app.get("/")
async def root():
    return {
        "service": {
            "name": "Devops-Course",
            "version": "1.0",
            "description": "Devops Course API",
            "framework": "fastapi",
        },
        "system":{
            "hostname": socket.gethostname(),
            "platform": platform.system(),
            "platform_version": platform.version(),
            "architecture": platform.architecture(),
            "cpu_count": platform.processor(),
            "python_version": platform.python_version(),
        },
        "runtime": {
            "uptime_seconds": f"{datetime.now() - datetime(1970, 1, 1)}",
            "uptime_human": f"{datetime.now() - datetime(1970, 1, 1)}",
            "current_time": f"{datetime.now()}",
            "timezone": "Porto-novo/Lagos",
        },
        "request": {
            "method": "GET",
            "url": "http://localhost:8000/",
            "headers": {},
            "client_ip": "127.0.0.1",
            "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36",

        }
    }