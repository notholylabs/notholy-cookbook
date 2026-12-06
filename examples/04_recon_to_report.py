"""Recon -> triage -> report pipeline with an LLM.

The model drives; read-only intel feeds it. Everything here targets a scope you
own (an acme-staging.test style host). No active traffic is sent from this
script — passive intel comes from the NotHoly MCP tools, and anything active you
decide to run stays on your machine under the CLI, with your approval.

    pip install openai
    export NOTHOLY_API_KEY=nh_...
    python examples/04_recon_to_report.py
"""
import os
from openai import OpenAI

client = OpenAI(base_url="https://api.notholy.com/v1",
                api_key=os.environ["NOTHOLY_API_KEY"])
model = os.getenv("NOTHOLY_MODEL") or client.models.list().data[0].id

SCOPE = "acme-staging.test"  # a target you are authorized to test

# In a real run these notes come from your own passive recon / the MCP recon_*
# and cve_* tools. Here they are inline so the example runs with no setup.
findings = """
- /api/v2/orders/{id} returns another user's order when id is incremented (IDOR)
- Server header leaks framework version X 2.1.0, known CVE in that range
- Password reset token is a 4-digit code, 10 attempts allowed
"""

def ask(prompt):
    return client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
    ).choices[0].message.content

triage = ask(
    f"Scope: {SCOPE}. Triage these findings by severity with a one-line CVSS "
    f"rationale each. Flag anything needing a safe PoC on my own scope:\n{findings}"
)
print("# Triage\n", triage)

report = ask(
    f"Write a concise pentest report section for {SCOPE} from this triage. "
    f"Impact, reproduction on my own scope, and remediation per item:\n{triage}"
)
print("\n# Report\n", report)
