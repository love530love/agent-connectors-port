# PyCharm MCP connector

PyCharm exposes its AI assistant tools over MCP on two transports. Both were
observed on this machine on 2026-12-10.

## Transports

| Transport | Address | Works unelevated? |
| --- | --- | --- |
| stdio | `pycharm64.exe stdioMcpServer` | **No.** Fails with WinError 740 when the IDE launcher carries a RUNASADMIN compatibility flag. |
| Streamable HTTP | `http://127.0.0.1:64462/stream` | Yes, when the IDE is running. |
| SSE | `http://127.0.0.1:64462/sse` | Yes. This is what `bin/launch_pycharm_mcp.py` proxies. |

The port is the IDE's built-in server port. It is not discovered automatically;
it is read from config.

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

A listening socket is not proof the server answers. On 2026-12-10 port 64462
returned `http_code=000` with no listener, meaning PyCharm was closed. Check
both:

```bash
netstat -ano -p tcp | grep ':64462 .*LISTENING'
curl -s -m 6 -o /dev/null -w '%{http_code}\n' http://127.0.0.1:64462/stream
```

`000` with a listener present means the kernel accepted the connection and the
user-space server never answered. Treat that as wedged, not healthy.

## Enabling it in PyCharm

The MCP server is a bundled JetBrains plugin. In the IDE: Settings → Plugins →
Installed → "MCP Server", then confirm the built-in server port matches config.