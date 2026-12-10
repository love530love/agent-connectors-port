#!/usr/bin/env python3
"""Expose PyCharm's built-in MCP server to a stdio-only MCP client.

PyCharm ships the same tools over two transports. Spawning
`pycharm64.exe stdioMcpServer` from an unelevated process fails with WinError 740
when the IDE launcher carries a RUNASADMIN compatibility flag, so the loopback
SSE endpoint is the reliable route. This proxy re-serves that endpoint on stdio.

Configuration comes from AGENT_CONNECTORS_PORT_CONFIG, or
~/.agent-connectors-port/config.json:

    {"pycharm": {"port": 64462, "project_path": "H:/PythonProjects3/Win_ComfyUI"}}

`port` must match the IDE's built-in server; it is not discovered automatically.
"""

import json
import os
import sys
from pathlib import Path

import anyio
import mcp.types as types
from mcp import ClientSession
from mcp.client.sse import sse_client
from mcp.server.lowlevel import Server
from mcp.server.stdio import stdio_server

PROXY_ENV = (
    "HTTP_PROXY",
    "HTTPS_PROXY",
    "ALL_PROXY",
    "NO_PROXY",
    "http_proxy",
    "https_proxy",
    "all_proxy",
    "no_proxy",
)


def config_path() -> Path:
    raw = os.environ.get(
        "AGENT_CONNECTORS_PORT_CONFIG", "~/.agent-connectors-port/config.json"
    )
    return Path(raw).expanduser()


def fail(message: str) -> None:
    print(f"[agent-connectors-port] {message}", file=sys.stderr, flush=True)
    raise SystemExit(2)


def load_config() -> dict:
    path = config_path()
    if not path.is_file():
        fail(f"missing config: {path}")
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        fail(f"cannot read config {path}: {exc}")


def root_error(exc: BaseException) -> BaseException:
    while isinstance(exc, BaseExceptionGroup) and exc.exceptions:
        exc = exc.exceptions[0]
    return exc


async def run_bridge(port: int) -> None:
    url = f"http://127.0.0.1:{port}/sse"
    server = Server("pycharm-mcp")

    @server.list_tools()
    async def list_tools() -> list[types.Tool]:
        async with sse_client(url) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                result = await session.list_tools()
                return result.tools

    @server.call_tool()
    async def call_tool(name: str, arguments: dict | None) -> list[types.ContentBlock]:
        async with sse_client(url) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                result = await session.call_tool(name, arguments or {})
                return result.content

    async with stdio_server() as (read, write):
        await server.run(read, write, server.create_initialization_options())


def main() -> None:
    config = load_config()
    pycharm = config.get("pycharm") or {}
    port = pycharm.get("port")
    if not isinstance(port, int):
        fail("config needs an integer pycharm.port")
    try:
        anyio.run(run_bridge, port)
    except BaseException as exc:
        cause = root_error(exc)
        fail(f"bridge to port {port} failed: {cause}")


if __name__ == "__main__":
    main()