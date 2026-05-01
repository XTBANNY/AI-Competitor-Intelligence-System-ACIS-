
from openai import OpenAI
client = OpenAI()

def run_reasoning(structured_data):
    prompt = f"""
You are a senior strategy analyst.

Data:
{structured_data}

Analyze step-by-step:
1. Why these changes happened
2. Strategic shift
3. What they are testing
4. Next move prediction
5. What it means for us

Output JSON:
{{
  "insight": "",
  "strategy_shift": "",
  "next_move_prediction": "",
  "risk_level": "",
  "recommended_action": ""
}}
"""

    res = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}]
    )

    return res.choices[0].message.content
