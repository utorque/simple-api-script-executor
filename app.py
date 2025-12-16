import os
import subprocess
from fastapi import FastAPI, Header, HTTPException, Depends
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from typing import List

import models
import schemas
from database import engine, get_db

# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

API_KEY = os.getenv("API_KEY")
SCRIPT_PATH = os.getenv("SCRIPT_PATH")

DEBUG = True


# Helper function to get or create default config
def get_user_config(db: Session) -> models.UserConfig:
    config = db.query(models.UserConfig).first()
    if not config:
        config = models.UserConfig()
        db.add(config)
        db.commit()
        db.refresh(config)
    return config


@app.post("/execute_reload")
async def execute_reload(
    x_api_key: str = Header(None),
    db: Session = Depends(get_db)
):
    if not API_KEY or not SCRIPT_PATH:
        raise HTTPException(status_code=500, detail="API_KEY or SCRIPT_PATH not configured")

    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")

    # Get user config for timeout and env vars
    config = get_user_config(db)
    timeout = config.default_timeout
    custom_env = dict(os.environ)
    custom_env.update(config.custom_env_vars or {})

    try:
        result = subprocess.run(
            [SCRIPT_PATH],
            capture_output=True,
            text=True,
            timeout=timeout,
            env=custom_env
        )
        return {
            "status": "success",
            "exit_code": result.returncode,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "user_context": {
                "user_name": config.user_name,
                "user_role": config.user_role,
                "timezone": config.timezone
            }
        }
    except subprocess.TimeoutExpired:
        raise HTTPException(status_code=408, detail="Script execution timeout")
    except Exception as e:
        if DEBUG:
            raise
        raise HTTPException(status_code=500, detail=f"Execution failed: {str(e)}")


# Config CRUD Endpoints
@app.get("/api/config", response_model=schemas.UserConfigResponse)
async def get_config(db: Session = Depends(get_db)):
    """Get current user configuration"""
    config = get_user_config(db)
    return config


@app.put("/api/config", response_model=schemas.UserConfigResponse)
async def update_config(
    config_update: schemas.UserConfigUpdate,
    db: Session = Depends(get_db)
):
    """Update user configuration"""
    config = get_user_config(db)

    # Update fields
    for field, value in config_update.model_dump(exclude_unset=True).items():
        setattr(config, field, value)

    db.commit()
    db.refresh(config)
    return config


@app.post("/api/config/reset", response_model=schemas.UserConfigResponse)
async def reset_config(db: Session = Depends(get_db)):
    """Reset configuration to defaults"""
    config = get_user_config(db)

    # Reset to defaults
    db.delete(config)
    db.commit()

    # Create new default config
    new_config = models.UserConfig()
    db.add(new_config)
    db.commit()
    db.refresh(new_config)

    return new_config


# Serve frontend
@app.get("/", response_class=HTMLResponse)
async def serve_frontend():
    """Serve the settings UI"""
    with open("static/index.html", "r") as f:
        return HTMLResponse(content=f.read())


# Mount static files
try:
    app.mount("/static", StaticFiles(directory="static"), name="static")
except RuntimeError:
    # Directory doesn't exist yet, will be created
    pass
