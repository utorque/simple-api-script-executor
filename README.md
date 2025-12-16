# Simple API Script Executor

Minimal FastAPI server that executes a script via authenticated API endpoint.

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

## Build

Docker image is automatically built and pushed to GitHub Container Registry on push to main branch.
