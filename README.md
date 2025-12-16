# Simple API Script Executor

Minimal FastAPI server that executes a script via authenticated API endpoint with comprehensive user configuration system.

## Features

- Authenticated script execution via API
- User configuration with time availability settings
- Global user context for AI integration
- Customizable script execution parameters
- Notification settings (email, webhooks)
- Custom environment variables
- Web-based settings UI
- SQLite database for configuration persistence

## Usage

### Environment Variables

- `API_KEY` - API key for authentication
- `SCRIPT_PATH` - Path to script to execute

### Docker Compose

```bash
export API_KEY=your-secret-key
export SCRIPT_PATH=/path/to/script.sh
docker compose up
```

### API Endpoint

```bash
curl -X POST http://localhost:8000/execute_reload \
  -H "X-API-Key: your-secret-key"
```

### Local Development

```bash
pip install -r requirements.txt
export API_KEY=test
export SCRIPT_PATH=/path/to/script.sh
uvicorn app:app --reload
```

## User Configuration

Access the settings UI at `http://localhost:8000/` to configure:

- User information and AI context
- Time availability and work schedule
- Script execution settings (timeout, retries, etc.)
- Notification preferences
- Custom environment variables
- Logging settings

See [USER_CONFIG.md](USER_CONFIG.md) for detailed documentation.

## API Endpoints

- `POST /execute_reload` - Execute the configured script (requires API key)
- `GET /api/config` - Get current user configuration
- `PUT /api/config` - Update user configuration
- `POST /api/config/reset` - Reset configuration to defaults
- `GET /` - Settings UI

## Build

Docker image is automatically built and pushed to GitHub Container Registry on push to main branch.
