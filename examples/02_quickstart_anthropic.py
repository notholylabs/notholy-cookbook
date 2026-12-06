"""Anthropic-compatible endpoint for a security agent.

The same models answer on the Anthropic Messages API, so Claude tooling works
by swapping the base URL.
    pip install anthropic
    export NOTHOLY_API_KEY=nh_...
    python examples/02_quickstart_anthropic.py
"""
import os
from anthropic import Anthropic

client = Anthropic(
    base_url="https://api.notholy.com",
    api_key=os.environ["NOTHOLY_API_KEY"],
)

msg = client.messages.create(
    model=os.getenv("NOTHOLY_MODEL", "MODEL_ID"),  # set NOTHOLY_MODEL to a catalog id
    max_tokens=1024,
    messages=[
        {"role": "user",
         "content": "Summarize this decompiled function and name the likely bug class:\n\n"
                    "int f(char*s){char b[32];strcpy(b,s);return 0;}"},
    ],
)
print(msg.content[0].text)
