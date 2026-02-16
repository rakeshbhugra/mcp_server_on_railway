import contextlib

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings

# --- MCP Server ---

mcp = FastMCP(
    name="MyMCP",
    streamable_http_path="/mcp",
    transport_security=TransportSecuritySettings(
        enable_dns_rebinding_protection=True,
        allowed_hosts=[
            "localhost:*",
            "127.0.0.1:*",
            "firstmcp-production-5aaa.up.railway.app",
        ],
    ),
)


@mcp.tool()
def greet(name: str) -> str:
    """Greet someone by name."""
    return f"Hello, {name}!"


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers together."""
    return a + b


# --- FastAPI App ---

@contextlib.asynccontextmanager
async def lifespan(app: FastAPI):
    async with mcp.session_manager.run():
        yield


app = FastAPI(lifespan=lifespan)


@app.get("/", response_class=HTMLResponse)
def home():
    return "<h1>MCP Server is running</h1><p>Connect to <code>/mcp</code></p>"


app.mount("/", mcp.streamable_http_app())
