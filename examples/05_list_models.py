"""List models from the API instead of hardcoding one.

Model ids and names come from your account's catalog and can change. Always
discover them at runtime.
    pip install openai
    export NOTHOLY_API_KEY=nh_...
    python examples/05_list_models.py
"""
import os
from openai import OpenAI

client = OpenAI(base_url="https://api.notholy.com/v1",
                api_key=os.environ["NOTHOLY_API_KEY"])

for m in client.models.list().data:
    print(m.id)

# Pick one with: model = next(m.id for m in client.models.list().data)
