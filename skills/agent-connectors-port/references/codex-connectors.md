# Codex connector inventory

Source: `%USERPROFILE%\.codex\config.toml` (read 2026-12-10). Tokens are replaced
by `${ENV}` placeholders; the live values stay only in the Codex config on this
machine and are never committed.

## MCP servers

| Server | Transport | Command / endpoint | Notes |
| --- | --- | --- | --- |
| `node_repl` | stdio | `node_repl.exe` from the Codex app package | Codex-internal. Depends on `CODEX_HOME`, named pipes and a trusted-services map, so it is **not portable** to another host. |
| `ai-browser-bridge` | stdio | `node.exe K:/PythonProjects5/AI-Browser-Bridge/src/mcp.js` | Already wired in Qoder as the `ai-browser-bridge` local plugin. |
| `kernelgen` | sse | `https://kernelgen.flagos.io/sse/` | Needs `KERNELGEN_TOKEN` (Bearer). |
| `kernelgen-mcp` | sse | `https://kernelgen.flagos.io/sse` | Same host and token as `kernelgen`, trailing slash differs. |
| `rea` | stdio | `node.exe .../rea-agents/scripts/rea.mjs mcp` | Reverse-engineering agent CLI. Already wired in Qoder as the `rea` MCP server. |
| `pycharm` | streamable HTTP | `http://127.0.0.1:64462/stream` | Loopback only; requires a running IDE. See `pycharm-mcp.md`. |

## Plugins

Codex plugins fall into two groups, and only the second one is portable.

| Plugin | Origin | Portable to Qoder? |
| --- | --- | --- |
| `blender-personal@personal` | This machine's own source tree | Yes. Already shipped as the `blender-personal` local plugin, v0.7.1. |
| `browser`, `computer-use`, `unified-computer-use`, `chrome`, `visualize`, `codex-app-tools` | `openai-bundled` | No. These are Codex product built-ins, not MCP servers. Qoder covers the same ground with `computer-use@qoder-bundler`, the `chrome-devtools-mcp` plugin and the built-in browser. |
| `documents`, `pdf`, `spreadsheets`, `presentations`, `template-creator` | `openai-primary-runtime` | No. Product runtime plugins. Qoder equivalents are `office-docx`, `office-excel` and `Presentations`. |

## Already in Qoder, no port needed

`ai-browser-bridge`, `kernelgen`, `rea`, `node_repl` (as a built-in Qoder MCP
server) and `blender-personal`. Verify with `mcp_list` before adding duplicates.