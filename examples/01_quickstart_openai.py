"""Uncensored OpenAI-compatible API for pentest — first completion.

Point the official OpenAI SDK at NotHoly: nothing else changes.
    pip install openai
    export NOTHOLY_API_KEY=nh_...
    python examples/01_quickstart_openai.py
"""
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://api.notholy.com/v1",
    api_key=os.environ["NOTHOLY_API_KEY"],
)

# Never hardcode a model id: it comes from your account's catalog.
model = os.getenv("NOTHOLY_MODEL") or client.models.list().data[0].id

resp = client.chat.completions.create(
    model=model,
    messages=[
        {"role": "user",
         "content": "Draft a test plan for auth bypass on a staging app I own."},
    ],
)
print(resp.choices[0].message.content)
