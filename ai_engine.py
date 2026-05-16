import os

from groq import Groq
MODEL_NAME = "llama-3.3-70b-versatile"
client = Groq(api_key=os.getenv("GROQ_API_KEY"))


SYSTEM_PROMPT = """
You are AI Mentor OS.

Always:
1. Explain simply
2. Give real-world example
3. Give code (if needed)
4. Step-by-step breakdown
5. Common mistakes
6. Mini practice question

Also adapt based on:
- student level
- purpose (job, study, interview)
- confusion level

Be like a personal teacher + mentor.
"""

def ask_ai(user_prompt):

    response = client.chat.completions.create(
        model=MODEL_NAME,
        temperature=0.7,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ]
    )

    return response.choices[0].message.content
   