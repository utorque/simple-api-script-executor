# User Configuration System

This document describes the user configuration system for the Script Executor API.

## Overview

The user configuration system allows you to customize script execution behavior, set time availability, provide AI context, and configure notifications.

## Configuration Options

### User Information & AI Context

These fields provide context to AI systems and are included in execution logs:

- **user_name**: Your name
- **user_role**: Your role (e.g., "DevOps Engineer", "Developer")
- **user_context**: Additional context for AI systems

### Time Availability & Schedule

Define when scripts can be executed (useful for scheduled tasks):

- **timezone**: Your timezone (e.g., "UTC", "America/New_York")
- **work_hours_start**: Start of work hours (HH:MM format)
- **work_hours_end**: End of work hours (HH:MM format)
- **work_days**: Array of active work days

### Script Execution Settings

Control how scripts are executed:

- **default_timeout**: Script execution timeout in seconds (1-300)
- **max_concurrent_executions**: Maximum concurrent script executions (1-20)
- **enable_auto_retry**: Automatically retry failed executions
- **max_retries**: Maximum retry attempts (0-10)

### Notification Settings

Configure execution notifications:

- **notification_email**: Email for notifications
- **webhook_url**: Webhook URL for execution results
- **notify_on_success**: Send notifications on successful executions
- **notify_on_failure**: Send notifications on failed executions

### Environment Variables

- **custom_env_vars**: JSON object of custom environment variables passed to scripts

### Logging Settings

- **enable_detailed_logging**: Enable verbose logging
- **log_retention_days**: Number of days to retain logs (1-365)

## API Endpoints

### Get Current Configuration

```bash
GET /api/config
```

Returns the current user configuration.

### Update Configuration

```bash
PUT /api/config
Content-Type: application/json

{
  "user_name": "John Doe",
  "timezone": "America/New_York",
  "default_timeout": 60,
  "custom_env_vars": {
    "MY_VAR": "value"
  }
}
```

Updates configuration fields. Only provided fields are updated.

### Reset to Defaults

```bash
POST /api/config/reset
```

Resets all configuration to default values.

## Settings UI

Access the settings UI by navigating to the root URL:

```
http://localhost:8000/
```

The web interface provides a user-friendly form to view and update all configuration options.

## Usage in Script Execution

The configuration is automatically applied when executing scripts:

1. **Timeout**: Uses `default_timeout` value
2. **Environment Variables**: Merges `custom_env_vars` with system environment
3. **User Context**: Returns user info in execution response

Example execution response with user context:

```json
{
  "status": "success",
  "exit_code": 0,
  "stdout": "...",
  "stderr": "...",
  "user_context": {
    "user_name": "John Doe",
    "user_role": "DevOps Engineer",
    "timezone": "America/New_York"
  }
}
```

## Database

Configuration is stored in a SQLite database (`config.db`) with a single `user_config` table.

The database is automatically created on first run.

### Database Migrations

When updating the application with schema changes, use the migration script:

```bash
python migrate.py
```

This script will:
1. Create a timestamped backup of your current database (e.g., `config_backup_20231216_143022.db`)
2. Update the schema to match the latest model
3. Preserve all existing configuration data

**In Production (Docker):**

```bash
# Access the running container
docker exec -it <container_name> python migrate.py

# Or copy the script and run it on the database file
docker cp <container_name>:/app/config.db ./config.db
python migrate.py
docker cp ./config.db <container_name>:/app/config.db
```

## Default Values

```python
user_name = ""
user_role = ""
user_context = ""
timezone = "UTC"
work_hours_start = "09:00"
work_hours_end = "17:00"
work_days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
default_timeout = 30
max_concurrent_executions = 5
enable_auto_retry = False
max_retries = 3
notification_email = ""
webhook_url = ""
notify_on_success = False
notify_on_failure = True
custom_env_vars = {}
enable_detailed_logging = True
log_retention_days = 30
```
