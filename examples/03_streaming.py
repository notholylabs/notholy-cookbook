"""Stream chat completions for a long recon writeup.

Streaming keeps a long report flowing instead of waiting for the whole thing.
    pip install openai
    export NOTHOLY_API_KEY=nh_...
    python examples/03_streaming.py
"""
import os
from openai import OpenAI

client = OpenAI(base_url="https://api.notholy.com/v1",
                api_key=os.environ["NOTHOLY_API_KEY"])
model = os.getenv("NOTHOLY_MODEL") or client.models.list().data[0].id

stream = client.chat.completions.create(
    model=model,
    stream=True,
    messages=[{"role": "user",
               "content": "Write the recon methodology section for a web app pentest report."}],
)
for chunk in stream:
    delta = chunk.choices[0].delta.content
    if delta:
        print(delta, end="", flush=True)
print()
