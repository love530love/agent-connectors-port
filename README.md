# Agent Connectors Port

Portable connector inventory and launchers that carry MCP servers from **Codex**,
**WorkBuddy CN** and **PyCharm** into **Qoder**, without shipping secrets.

## Why this exists

On 2026-12-10 an audit of three agent products on one machine found that most
connectors were already configured in Qoder, but nothing recorded *which*
connector came from *where*, or what each one needs to run. This repository is
that record, plus the one launcher that was actually missing.

## What is here

| Path | Purpose |
| --- | --- |
| `.qoder-plugin/plugin.json` | Qoder plugin manifest |
| `.mcp.json` | Three server declarations (`kernelgen`/`codexpro` use `${ENV}` placeholders) |
| `bin/launch_pycharm_mcp.py` | stdio ↔ loopback SSE proxy for PyCharm |
| `skills/agent-connectors-port/SKILL.md` | Decision rules for porting a connector |
| `skills/agent-connectors-port/references/codex-connectors.md` | Codex MCP and plugin inventory |
| `skills/agent-connectors-port/references/workbuddy-connectors.md` | 92 WorkBuddy CN connectors |
| `skills/agent-connectors-port/references/pycharm-mcp.md` | PyCharm transports and verification |
| `CONNECTORS.md` | Required environment variables and exclusions |

## Declared MCP servers

| Server | Transport | Needs |
| --- | --- | --- |
| `kernelgen` | SSE | `KERNELGEN_TOKEN` |
| `pycharm-mcp` | stdio → SSE | a Python with `mcp<2` + local config |
| `codexpro` | Streamable HTTP | `CODEXPRO_URL` + `CODEXPRO_TOKEN` |

These three were chosen because they are the gap: `kernelgen` exists in Qoder
without a portable declaration, PyCharm had a launcher buried inside another
plugin, and `codexpro` pointed at a dead port with no documentation.

## Already wired — do not duplicate

`ai-browser-bridge`, `rea`, `blender-personal` and Qoder's own `node-repl` are
already present. Check with `mcp_list` before adding anything.

## Install

```bash
# 1. supply the credentials (see CONNECTORS.md)
export KERNELGEN_TOKEN=...

# 2. provision the PyCharm proxy interpreter and its config
python -m venv ~/.agent-connectors-port/.venv
~/.agent-connectors-port/.venv/Scripts/python.exe -m pip install "mcp<2"
mkdir -p ~/.agent-connectors-port
# then create config.json per CONNECTORS.md, and point .mcp.json at that python

# 3. install the plugin ZIP through Qoder's installer
qoder plugin install https://github.com/love530love/agent-connectors-port/releases/download/v0.1.1/agent-connectors-port-0.1.1.zip --scope user
```

v0.1.1 is published (tag and ZIP asset). Do not fall back to the v0.1.0 asset: it
declares `pycharm-mcp.command` as `${QODER_PYTHON}`, a variable Qoder has never
defined, so that server fails silently. `QODER_PYTHON` occurs 0 times in the
`app.asar` of Qoder 0.6.8 and 0.6.9, while `QODER_PLUGIN_ROOT` occurs 6 times and
`PLUGIN_ROOT` 15 — Qoder substitutes the root and data variables, not an
interpreter.

The plugin declares servers whose variables are unset, so Qoder will report them
as unavailable until you provide them. That is the intended default: a public
repository must not enable a credentialed endpoint by default.

## Verification status

Observed on 2026-12-12:

- `bin/launch_pycharm_mcp.py`, run by the venv above, completes a full MCP
  handshake against a local loopback SSE upstream: `initialize` →
  `tools/list` → `call_tool` round trip. The proxy itself works.
- PyCharm port 64462 at the same moment: no listener, `netstat` empty. The IDE
  was closed, so the proxy was **not** exercised against the real IDE; it now
  reports that as `port 64462 is not listening …` rather than a generic
  TaskGroup error.
- CodexPro port 8793: `http_code=000`. Not exercised.
- Codex `config.toml`, WorkBuddy `mcp.json`, Qoder `settings.json`: read and
  transcribed. Secret values were redacted at transcription time.

The only unverified link is a live PyCharm behind the proxy.