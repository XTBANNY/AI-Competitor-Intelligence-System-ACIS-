
from openai import OpenAI
client = OpenAI()

def structure_content(text):
    prompt = f"""
You are a competitor intelligence analyst.

Convert the following content into structured JSON:

{text}

Output format:
{{
  "product_updates": [],
  "marketing_changes": [],
  "pricing_changes": [],
  "feature_changes": [],
  "signals": []
}}
"""

    res = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return res.choices[0].message.content
