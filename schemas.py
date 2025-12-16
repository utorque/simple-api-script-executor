from pydantic import BaseModel, Field
from typing import List, Dict, Optional

class UserConfigBase(BaseModel):
    # Global User Info (for AI context)
    user_name: Optional[str] = ""
    user_role: Optional[str] = ""
    user_context: Optional[str] = ""

    # Time Availability Settings
    timezone: Optional[str] = "UTC"
    work_hours_start: Optional[str] = "09:00"
    work_hours_end: Optional[str] = "17:00"
    work_days: Optional[List[str]] = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

    # Script Execution Settings
    default_timeout: Optional[int] = Field(default=30, ge=1, le=300)
    max_concurrent_executions: Optional[int] = Field(default=5, ge=1, le=20)
    enable_auto_retry: Optional[bool] = False
    max_retries: Optional[int] = Field(default=3, ge=0, le=10)

    # Notification Settings
    notification_email: Optional[str] = ""
    webhook_url: Optional[str] = ""
    notify_on_success: Optional[bool] = False
    notify_on_failure: Optional[bool] = True

    # Environment Variables
    custom_env_vars: Optional[Dict[str, str]] = {}

    # AI/Logging Preferences
    enable_detailed_logging: Optional[bool] = True
    log_retention_days: Optional[int] = Field(default=30, ge=1, le=365)

class UserConfigCreate(UserConfigBase):
    pass

class UserConfigUpdate(UserConfigBase):
    pass

class UserConfigResponse(UserConfigBase):
    id: int

    class Config:
        from_attributes = True
