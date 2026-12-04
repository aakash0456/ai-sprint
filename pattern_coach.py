import json
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = "openai/gpt-oss-120b"

SYSTEM_PROMPT = """You are a DSA interview coach.
Given a LeetCode-style problem, identify the main pattern.
Respond ONLY with a JSON object with exactly these keys:
- "pattern": the main pattern, e.g. "Hashing", "Two Pointers", "Sliding Window", "Stack", "Binary Search", "DP"
- "signal": the words in the problem that point to this pattern
- "hint": one hint that nudges toward the solution WITHOUT giving it away
"""


def ask_llm(system_prompt: str, user_message: str) -> str:
    """Send one message to the LLM and return its reply as text."""
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message},
        ],
        response_format={"type": "json_object"},   # force valid JSON
    )
    return response.choices[0].message.content


def get_pattern(problem: str) -> dict:
    """Ask the coach about a problem and return the answer as a Python dict."""
    raw = ask_llm(SYSTEM_PROMPT, problem)
    return json.loads(raw)                          # JSON text → Python dict


if __name__ == "__main__":
    problem = (
        "Given an array of integers nums and an integer target, "
        "return the indices of the two numbers that add up to target."
    )
    result = get_pattern(problem)
    print("Pattern:", result["pattern"])
    print("Signal: ", result["signal"])
    print("Hint:   ", result["hint"])