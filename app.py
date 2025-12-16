import os
import subprocess
from fastapi import FastAPI, Header, HTTPException

app = FastAPI()

API_KEY = os.getenv("API_KEY")
SCRIPT_PATH = os.getenv("SCRIPT_PATH")

DEBUG=True

@app.post("/execute_reload")
async def execute_reload(x_api_key: str = Header(None)):
    if not API_KEY or not SCRIPT_PATH:
        raise HTTPException(status_code=500, detail="API_KEY or SCRIPT_PATH not configured")

    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")

    try:
        result = subprocess.run([SCRIPT_PATH], capture_output=True, text=True, timeout=30)
        return {
            "status": "success",
            "exit_code": result.returncode,
            "stdout": result.stdout,
            "stderr": result.stderr
        }
    except subprocess.TimeoutExpired:
        raise HTTPException(status_code=408, detail="Script execution timeout")
    except Exception as e:
        if DEBUG:
            raise
        raise HTTPException(status_code=500, detail=f"Execution failed: {str(e)}")
