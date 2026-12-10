# Connectors

Every endpoint below needs configuration that is **not** in this repository.
Set the named environment variable, or edit the local config file, before
enabling a server.

## Required environment variables

| Variable | Used by | What it is |
| --- | --- | --- |
| `KERNELGEN_TOKEN` | `kernelgen` | Bearer token for `https://kernelgen.flagos.io/sse/`. Obtain from the FlagGems kernelgen service. Expires; re-issue rather than reusing a stale value. |
| `CODEXPRO_URL` | `codexpro` | Full MCP endpoint of a running CodexPro instance, e.g. `http://127.0.0.1:8793/mcp`. |
| `CODEXPRO_TOKEN` | `codexpro` | The `CODEXPRO_HTTP_TOKEN` configured on that CodexPro instance. Loopback binds may run without one. |
| `QODER_PYTHON` | `pycharm-mcp` | Python interpreter that has the `mcp` and `anyio` packages. Qoder's bundled Node runtime is not usable here. |

## Local config file

`bin/launch_pycharm_mcp.py` reads `%USERPROFILE%\.agent-connectors-port\config.json`
(override with `AGENT_CONNECTORS_PORT_CONFIG`):

```json
{
  "pycharm": { "port": 64462, "project_path": "H:/PythonProjects3/Win_ComfyUI" }
}
```

See [pycharm-mcp.md](skills/agent-connectors-port/references/pycharm-mcp.md) for
how to confirm the port and how to verify the endpoint answers.

## Per-connector credentials from WorkBuddy CN

Three WorkBuddy connectors carry credentials as upstream `${ENV}` placeholders,
so they can be copied verbatim once you supply a value:

| Connector | Variable |
| --- | --- |
| `gildata` | `GILDATA_TOKEN` |
| `patsnap-search` | `PATSNAP_API_KEY` |
| `tencent-map` | `TENCENT_MAP_KEY` |

The other 89 WorkBuddy connectors authenticate through their own OAuth or
account flow when enabled. This repository does not store or proxy that.

## Deliberately excluded

- **Codex `openai-bundled` / `openai-primary-runtime` plugins.** Product built-ins,
  not MCP servers. Qoder equivalents: `computer-use@qoder-bundler`, the built-in
  browser, `chrome-devtools-mcp`, `office-docx`, `office-excel`, `Presentations`.
- **Codex `node_repl`.** Bound to `CODEX_HOME`, named pipes and a trusted-services
  map inside the Codex app package. It cannot run outside Codex. Qoder ships its
  own `node-repl` MCP server.
- **All 92 WorkBuddy connector declarations.** They are catalogued in
  [workbuddy-connectors.md](skills/agent-connectors-port/references/workbuddy-connectors.md)
  but not enabled, because every one is `disabled: true` in WorkBuddy itself and
  `connector-states.json` reports `enabled: []`. Enabling one is an account-level
  decision per connector.
- **The Codex ChatGPT bridge token.** `~/.codex/chatgpt-codex-bridge/` holds a
  Cloudflare tunnel URL with an embedded `bridge_token`. That is a live
  credential for a public tunnel and is never committed.