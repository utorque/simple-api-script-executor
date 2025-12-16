from sqlalchemy import Column, Integer, String, JSON, Boolean
from database import Base

class UserConfig(Base):
    __tablename__ = "user_config"

    id = Column(Integer, primary_key=True, index=True)

    # Global User Info (for AI context)
    user_name = Column(String, default="")
    user_role = Column(String, default="")
    user_context = Column(String, default="")  # Additional context for AI

    # Time Availability Settings
    timezone = Column(String, default="UTC")
    work_hours_start = Column(String, default="09:00")  # Format: HH:MM
    work_hours_end = Column(String, default="17:00")    # Format: HH:MM
    work_days = Column(JSON, default=["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])

    # Script Execution Settings
    default_timeout = Column(Integer, default=30)  # seconds
    max_concurrent_executions = Column(Integer, default=5)
    enable_auto_retry = Column(Boolean, default=False)
    max_retries = Column(Integer, default=3)

    # Notification Settings
    notification_email = Column(String, default="")
    webhook_url = Column(String, default="")
    notify_on_success = Column(Boolean, default=False)
    notify_on_failure = Column(Boolean, default=True)

    # Environment Variables (as JSON)
    custom_env_vars = Column(JSON, default={})

    # AI/Logging Preferences
    enable_detailed_logging = Column(Boolean, default=True)
    log_retention_days = Column(Integer, default=30)
