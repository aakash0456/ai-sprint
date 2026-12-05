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
- "Difficulty": return the difficulty ("Easy", "Medium" or "Hard")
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


def get_pattern(problem: str) -> dict | None:
    """Ask the coach about a problem and return the answer as a Python dict."""
    raw = ask_llm(SYSTEM_PROMPT, problem)
    try:
        return json.loads(raw)                       # blank 1: the risky line
    except json.JSONDecodeError:                     # blank 2: the error json.loads raises
        print("Sorry, the coach gave a confusing answer. Please try again.")
        return None                          # JSON text → Python dict


if __name__ == "__main__":
    # problem = (
    #     "Given an array of integers nums and an integer target, "
    #     "return the indices of the two numbers that add up to target."
    # )

    problem = input("Please enter the problem: ")
    result = get_pattern(problem)
    if result is not None:
        print("Pattern:   ", result.get("pattern", "Unknown"))
        print("Signal:    ", result.get("signal", "Unknown"))
        print("Hint:      ", result.get("hint", "Unknown"))
        print("Difficulty:", result.get("difficulty", "Unknown"))