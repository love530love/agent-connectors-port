#!/usr/bin/env python3
"""Expose PyCharm's MCP server to a stdio-only MCP client.

PyCharm already ships a stdio entry, `pycharm64.exe stdioMcpServer`, but it is a
pure proxy: it dies when the IDE is not running and the launcher reports that as
"Cannot start the IDE". An earlier version of this docstring claimed the stdio
route failed unelevated with WinError 740; a controlled spawn on 2026-12-12
disproved that. This proxy is only worth using where the client cannot speak
HTTP at all — prefer pointing the client straight at
`http://127.0.0.1:<port>/stream`.

Configuration comes from AGENT_CONNECTORS_PORT_CONFIG, or
~/.agent-connectors-port/config.json:

    {"pycharm": {"port": 64462, "project_path": "H:/PythonProjects3/Win_ComfyUI"}}

`port` is PyCharm's MCP server port, not its built-in server port (63342 here).
It is not discovered automatically.

The interpreter needs `mcp<2`: the 2.x line removed the
`@server.list_tools()`/`@server.call_tool()` registration used below.
"""

import json
import os
import socket
import sys
from pathlib import Path

import anyio
import mcp.types as types
from mcp import ClientSession
from mcp.client.sse import sse_client
from mcp.server.lowlevel import Server
from mcp.server.stdio import stdio_server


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


def probe(port: int) -> str:
    """Report the upstream state in terms that identify the failing layer."""
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=2.0):
            return f"port {port} is listening"
    except OSError as exc:
        return (
            f"port {port} is not listening ({exc.strerror or exc}); start PyCharm "
            "and enable Settings > Tools > MCP Server"
        )


async def run_bridge(port: int) -> None:
    url = f"http://127.0.0.1:{port}/sse"
    server = Server("pycharm-mcp")

    @server.list_tools()
    async def list_tools() -> list[types.Tool]:
        try:
            async with sse_client(url) as (read, write):
                async with ClientSession(read, write) as upstream:
                    await upstream.initialize()
                    result = await upstream.list_tools()
                    return result.tools
        except Exception as exc:
            raise RuntimeError(f"{probe(port)}: {root_error(exc)}") from None

    @server.call_tool()
    async def call_tool(name: str, arguments: dict | None) -> list[types.ContentBlock]:
        try:
            async with sse_client(url) as (read, write):
                async with ClientSession(read, write) as upstream:
                    await upstream.initialize()
                    result = await upstream.call_tool(name, arguments or {})
                    return result.content
        except Exception as exc:
            raise RuntimeError(f"{probe(port)}: {root_error(exc)}") from None

    print(f"[agent-connectors-port] stdio -> {url}: {probe(port)}", file=sys.stderr, flush=True)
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
