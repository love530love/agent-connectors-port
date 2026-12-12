# PyCharm MCP connector

PyCharm 2026.3.1 (build `PY-263.8311.194`) exposes its AI assistant tools over
MCP from a bundled plugin. Re-verified on this machine 2026-12-12.

## Transports

| Transport | Address | Status |
| --- | --- | --- |
| Streamable HTTP | `http://127.0.0.1:64462/stream` | Works. Verified 2026-12-12. |
| SSE | `http://127.0.0.1:64462/sse` | Works. This is what `bin/launch_pycharm_mcp.py` proxies. |
| stdio | `pycharm64.exe stdioMcpServer` | Works, but only while the IDE is running. See below. |

All three need a running PyCharm. None of them starts the IDE.

## The port is the MCP port, not the built-in server port

64462 is the MCP server. The JetBrains built-in server is a different port
(63342 on this machine). Both listen on the IDE process, so `netstat` alone does
not tell them apart. The MCP one is named in the IDE log:

```
io.ktor.server.Application - Responding at http://127.0.0.1:64462
```

JetBrains writes its own client config to `%APPDATA%\JetBrains\Air\mcp.json`
using the streamable form:

```json
"pycharm": { "type": "remote", "url": "http://127.0.0.1:64462/stream" }
```

## Why `stdioMcpServer` panics

`stdioMcpServer` is a real, declared entry point — `product-info.json`
`launch[0].customCommands`, main class
`com.intellij.mcpserver.stdio.McpStdioRunnerKt`, all 254 boot classpath jars
present. It is **not** an IDE launcher. It is a stdio↔SSE proxy: it reads
`IJ_MCP_SERVER_PORT` and connects to `http://localhost:<port>/sse`. It never
starts an IDE.

So when the IDE is closed, half-dead, or its MCP server is not up, the proxy has
nothing to connect to and its JVM dies:

```
io.ktor.client.plugins.sse.SSEClientException
Caused by: java.net.ConnectException
Caused by: java.nio.channels.ClosedChannelException
Exception in thread "main"
```

The Rust launcher wrapping it then reports that Java failure as an IDE failure:

```
Cannot start the runtime
Caused by: JVM thread panicked: Any { .. }
Please try to reinstall the IDE.
```

`Any { .. }` is the Rust `Debug` rendering of a panic payload that cannot be
downcast to a string, so the real exception text is lost from the dialog. The
dialog is therefore misleading: reinstalling the IDE does not help.

A client that retries on a fixed interval turns one dead IDE into a stack of
these dialogs plus a pile of `pycharm64.exe stdioMcpServer` processes. Observed
here at roughly one retry every 17–23 s.

**Prefer the streamable HTTP form.** It spawns no launcher process, so this
failure mode cannot produce a dialog or a stranded process at all.

## Proxy prerequisites

`bin/launch_pycharm_mcp.py` needs an interpreter with `mcp<2`. On 2026-12-12 a
plain `pip install mcp` into a fresh venv resolved to 2.3.0, where the
`Server` object has no `list_tools`/`call_tool` decorators at all — the launcher
raises `AttributeError: 'Server' object has no attribute 'list_tools'` before it
can serve anything. `pip install "mcp<2"` gives 1.30.0, which works.

The venv is created instead of installing into the Anaconda base interpreter
(`D:\A`) because a dry run there showed `mcp` would upgrade the existing
`pydantic`, `anyio`, `idna` and `typing_extensions`, and ComfyUI runs on that
interpreter.

## Verified handshake

Both routes were exercised against the live IDE on 2026-12-12 and returned the
same single tool, `execute_tool` (PyCharm routes everything through one tool;
`mcpToolFilter.xml` sets `invocationMode=VIA_ROUTER`).

Streamable HTTP, `POST http://127.0.0.1:64462/stream`:

```
initialize                -> HTTP 200, Mcp-Session-Id issued
notifications/initialized -> HTTP 202
tools/list                -> HTTP 200, 1 tool
```

stdio, `pycharm64.exe stdioMcpServer` with `IJ_MCP_SERVER_PORT=64462`:

```
initialize    -> {"id":1,"result":{"protocolVersion":"2024-11-05",
                "capabilities":{"tools":{"listChanged":true}},
                "serverInfo":{"name":"PyCharm MCP Server","version":"2026.3.1"}}}
tools/list    -> 1 tool: execute_tool
```

The stdio proxy in this repository was then driven as a real server over a pipe
against a loopback SSE stub, because the IDE was closed at that point:

```
initialize  -> serverInfo=pycharm-mcp protocol=2025-11-25
tools/list  -> 1 tool: ping_stub        (the stub's own tool, proxied)
call_tool   -> "stub-ok:ping_stub"      (round trip through the proxy)
```

Against the dead PyCharm port the same client gets
`port 64462 is not listening …; start PyCharm and enable Settings > Tools > MCP
Server`, which is what the proxy used to hide inside
`unhandled errors in a TaskGroup`.

## Configuration

`%USERPROFILE%\.agent-connectors-port\config.json`, or the path in
`AGENT_CONNECTORS_PORT_CONFIG`:

```json
{
  "pycharm": {
    "port": 64462,
    "project_path": "H:/PythonProjects3/Win_ComfyUI"
  }
}
```

`project_path` is advisory: it tells a human which project the IDE should have
open. The proxy does not set it, because the IDE decides that itself.

## Verifying the endpoint is live

A listening socket is not proof the server answers. Check both:

```bash
netstat -ano -p tcp | grep ':64462 .*LISTENING'
curl -s -m 6 -o /dev/null -w '%{http_code}\n' http://127.0.0.1:64462/stream
```

`000` with a listener present means the kernel accepted the connection and the
user-space server never answered. Treat that as wedged, not healthy.

## Enabling it in PyCharm

The MCP server is a bundled JetBrains plugin. In the IDE: Settings → Plugins →
Installed → "MCP Server". Consent and enablement live in
`%APPDATA%\JetBrains\PyCharm2026.3\options\mcpServer.xml`
(`enableMcpServer`, `consent`).

## Open questions

Not established, do not repeat as fact:

- Hung `stdioMcpServer` instances were seen staying `running` for ~30 minutes
  with no TCP connections, while a controlled spawn against a dead IDE exited on
  its own in 1.6 s. Why some hang instead of exiting is unknown.
- `bin/mcp-server.vmoptions` is declared by `product-info.json` but missing from
  this install. It is not the blocking cause — the run reaches the SSE connect
  stage — but the install is incomplete.