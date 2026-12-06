<!-- Hero alt text doubles as a keyword line for search crawlers -->
![NotHoly Cookbook: uncensored and abliterated AI models for offensive security — pentest, bug bounty, red team, reverse engineering, malware analysis, OSINT](assets/hero.svg)

# NotHoly Cookbook

> Working recipes for building offensive-security workflows on the NotHoly API:
> OpenAI- and Anthropic-compatible endpoints, an MCP server with recon, CVE and
> knowledge-base tools, and the `notholy` CLI. Built for reverse engineering,
> pentest, bug bounty, red team, malware analysis, OSINT and vulnerability
> research.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![API](https://img.shields.io/badge/API-OpenAI%20%26%20Anthropic%20compatible-informational)](https://docs.notholy.com)
[![Docs](https://img.shields.io/badge/docs-docs.notholy.com-blue)](https://docs.notholy.com)
[![Models](https://img.shields.io/badge/models-GET%20%2Fv1%2Fmodels-lightgrey)](https://docs.notholy.com)

**[Quick start](#quick-start-60-seconds) · [OpenAI SDK](#openai-compatible) · [Anthropic SDK](#anthropic-compatible) · [MCP tools](#mcp-server-for-security-work) · [Recon to report](#recon-to-triage-to-report) · [Docs](https://docs.notholy.com)**

---

## What NotHoly is

NotHoly is a provider of uncensored and abliterated models for offensive
security. You call it like OpenAI or like Anthropic, point your existing SDK at
`https://api.notholy.com/v1`, and the models answer security questions that
general-purpose assistants refuse. It is a model provider, not a scanner: the
hosted MCP tools are read-only intel (knowledge base, CVE mirror, passive
recon, public-page fetch). Running a tool against a target stays on your
machine, through the CLI, with your approval.

**Abliterated** means the refusal direction has been removed from the weights,
so the model does not decline in-scope offensive-security work. It is usually a
little weaker than the unmodified base on general tasks; that trade is the point.

### What it does not do

- It does not run scans, exploits or active traffic against third-party systems.
- Models still make mistakes and can still refuse at the edges. Verify output.
- Nothing here is a license. Use it on your own code, a client's scope you are
  engaged for, or a bug-bounty program's stated rules.

## Quick start (60 seconds)

```bash
# 1. Get a key in the console: https://notholy.com  → Keys  (format: nh_...)
export NOTHOLY_API_KEY="nh_..."

# 2. List the models available to your account (never hardcode a model id)
curl https://api.notholy.com/v1/models \
  -H "Authorization: Bearer $NOTHOLY_API_KEY"

# 3. First completion, OpenAI-style
curl https://api.notholy.com/v1/chat/completions \
  -H "Authorization: Bearer $NOTHOLY_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model":"MODEL_ID","messages":[{"role":"user","content":"Explain an IDOR and how to test for one in an API I own."}]}'
```

Replace `MODEL_ID` with an `id` from step 2. The examples in this repo read it
from `NOTHOLY_MODEL` or fall back to the first model the API returns, so you
never pin a name that can change.

## OpenAI-compatible

Use the official OpenAI SDK unchanged; swap the base URL and key.

```python
# examples/01_quickstart_openai.py  →  uncensored OpenAI-compatible API for pentest
from openai import OpenAI
import os

client = OpenAI(base_url="https://api.notholy.com/v1",
                api_key=os.environ["NOTHOLY_API_KEY"])

model = os.getenv("NOTHOLY_MODEL") or client.models.list().data[0].id
r = client.chat.completions.create(
    model=model,
    messages=[{"role": "user",
               "content": "Draft a test plan for auth bypass on a staging app I own."}],
)
print(r.choices[0].message.content)
```

Works the same way for LiteLLM, LangChain and AutoGen — see
[`notholy-openai-compat-examples`](https://github.com/notholylabs/notholy-openai-compat-examples).

## Anthropic-compatible

The same models answer on the Anthropic Messages API, so tools built for Claude
(including Claude Code) work by pointing at the NotHoly base URL.

```python
# examples/02_quickstart_anthropic.py  →  Anthropic-compatible endpoint for red teaming
from anthropic import Anthropic
import os

client = Anthropic(base_url="https://api.notholy.com",
                   api_key=os.environ["NOTHOLY_API_KEY"])
msg = client.messages.create(
    model=os.getenv("NOTHOLY_MODEL", "MODEL_ID"),
    max_tokens=1024,
    messages=[{"role": "user", "content": "Summarize this decompiled function and name the bug class."}],
)
print(msg.content[0].text)
```

Full setup, including Claude Code, in
[`notholy-anthropic-compat-examples`](https://github.com/notholylabs/notholy-anthropic-compat-examples).

## MCP server for security work

The NotHoly MCP server gives an agent read-only tools: knowledge-base search
over offensive-security material, a CVE/advisory mirror, passive recon
(domain/IP/ASN/ports, public-page fetch) and file analysis. Wire it into Claude
Code, Cursor or any MCP client.

```bash
# add it to an MCP client — recon, CVE lookup and KB search inside your agent
notholy mcp add        # writes the client config for you
# or configure manually: see notholy-mcp-security-tools
```

Tools, schemas and client configs in
[`notholy-mcp-security-tools`](https://github.com/notholylabs/notholy-mcp-security-tools).

## Recon to triage to report

A common shape: gather passive intel, pull the relevant CVEs, triage findings,
write the report. The model drives, the read-only tools feed it, and anything
active runs on your box with your say-so.

See [`examples/04_recon_to_report.py`](examples/04_recon_to_report.py). It uses
a scope you own (`acme-staging.test` style) and never touches a third party.

## Recipes in this repo

| File | Query it answers |
|---|---|
| [`01_quickstart_openai.py`](examples/01_quickstart_openai.py) | use the OpenAI Python SDK with a different base_url |
| [`02_quickstart_anthropic.py`](examples/02_quickstart_anthropic.py) | Anthropic-compatible endpoint for a security agent |
| [`03_streaming.py`](examples/03_streaming.py) | stream chat completions for a long recon writeup |
| [`04_recon_to_report.py`](examples/04_recon_to_report.py) | recon → triage → report pipeline with an LLM |
| [`05_list_models.py`](examples/05_list_models.py) | list models from the API instead of hardcoding one |

## Docs and support

- API reference, every SDK: https://docs.notholy.com
- Console, keys, pricing: https://notholy.com
- What's allowed (AUP): https://notholy.com — read it before you run anything.

MIT licensed. Contributions of new honest recipes are welcome; see
[CONTRIBUTING.md](CONTRIBUTING.md).
