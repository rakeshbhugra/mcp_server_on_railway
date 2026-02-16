# MCP Server on Railway

A simple MCP server built with FastAPI, ready to deploy on Railway.

## What it does

- `GET /` — health check HTML page
- `/mcp` — MCP endpoint with two tools: `greet` and `add`

## Run locally

```bash
uv run uvicorn main:app --reload
```

Or with Docker:

```bash
docker compose up --build
```

Then visit `http://localhost:8000`.

## Connect from Claude Code

```bash
claude mcp add my-server --transport http http://localhost:8000/mcp
```

## Deploy to Railway

### 1. Install Railway CLI

```bash
brew install railway
```

### 2. Login

```bash
railway login
```

### 3. Create project and deploy

```bash
railway init
railway up
```

### 4. Get a public URL

```bash
railway domain
```

### 5. Connect Claude Code to the deployed server

```bash
claude mcp add my-server --transport http https://YOUR-DOMAIN.up.railway.app/mcp
```
