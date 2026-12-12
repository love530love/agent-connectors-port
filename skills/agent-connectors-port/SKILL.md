---
name: agent-connectors-port
description: Use when wiring Codex, WorkBuddy CN or PyCharm MCP servers/connectors into Qoder, when checking which connector is already configured, or when a loopback MCP endpoint (PyCharm 64462, CodexPro 8793) refuses to connect.
---

# Agent Connectors Port

Carry MCP servers and connectors from three local agent products into Qoder:
Codex (`~/.codex/config.toml`), WorkBuddy CN
(`~/.workbuddy/connectors/default/mcp.json`) and PyCharm's built-in MCP server.

## Outcome

A connector is usable in Qoder when it appears as an MCP server, answers a real
request, and its credentials live outside the repository.

## Before adding anything, check what already exists

Most named connectors are already wired on this machine. Duplicating them
produces two servers exporting the same tools. Read the current state first:

```
mcp_list({ keyword: "<connector name>" })
```

Then read `~/.qoder/settings.json` under `mcpServers` and
`enabledPlugins`, and `~/.qoder/plugins/installed_plugins_v2.json` for locally
installed plugins. Confirm a name is absent before declaring a gap.

## Choosing the route

| Situation | Route |
| --- | --- |
| The connector is already an MCP server in Qoder | Do nothing. Verify it answers. |
| Loopback HTTP/SSE endpoint, stdio-only client | Port it with `bin/launch_pycharm_mcp.py`, adapted to the port. |
| Remote HTTPS endpoint needing a Bearer token | Declare it with `${ENV}` placeholders, never the literal token. |
| Another product's built-in plugin (Codex `openai-bundled`, WorkBuddy connector cards) | Not portable. Document the Qoder equivalent instead. |
| Codex-internal server bound to pipes and `CODEX_HOME` (`node_repl`) | Not portable. Leave it in Codex. |

## Porting a stdio-incompatible endpoint

`bin/launch_pycharm_mcp.py` re-serves a loopback SSE endpoint on stdio. Copy and
adapt it when the target differs. Keep the failure message explicit: a silent
`SystemExit(0)` reads as a healthy server to the client.

Declare the interpreter as an absolute path. Qoder substitutes
`${QODER_PLUGIN_ROOT}` and `${QODER_PLUGIN_DATA}` in a plugin manifest and nothing
else, so a `${...}` in `command` is not a variable the host will ever fill in.
The venv needs `mcp<2`; 2.x removed the server decorators this launcher relies on.

Reach for it only when the client cannot speak HTTP at all. PyCharm's own
`pycharm64.exe stdioMcpServer` already does stdio, and an earlier note here
claimed it failed unelevated with WinError 740 — that was wrong, disproved by a
controlled spawn on 2026-12-12. Its real failure mode is different: it is a
pure proxy, so when the IDE is not running its JVM dies and the launcher reports
it as "Cannot start the IDE", which a retrying client turns into a dialog storm.
See [pycharm-mcp.md](references/pycharm-mcp.md).

## Secret handling

This repository is public. Never commit:

- Bearer tokens, API keys, cookies, or session-bearing URLs.
- `Authorization` headers with literal values.
- Loopback tokens such as CodexPro's `CODEXPRO_HTTP_TOKEN`.

Declare `${ENV}` placeholders and name the variable in `CONNECTORS.md`. Several
WorkBuddy connectors already use upstream `${ENV}` form (`GILDATA_TOKEN`,
`PATSNAP_API_KEY`, `TENCENT_MAP_KEY`) and can be copied verbatim.

## Verifying an endpoint, not just a socket

A listening TCP socket proves only that the kernel stack is alive. Require a
real HTTP read:

```bash
curl -s -m 6 -o /dev/null -w '%{http_code}\n' http://127.0.0.1:<port>/stream
```

`http_code=000` with a listener means the user-space server never answered.
`000` with no listener means the product is closed. Report which one was
observed; never describe an unprobed endpoint as working.

## Deliverables

State, for each connector: where it came from, whether it is already in Qoder,
what it needs to run, and what was deliberately excluded. Do not claim a
connector is connected without an observed successful call.