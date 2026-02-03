import dotenv
dotenv.load_dotenv()

from langchain_openai import ChatOpenAI
import os
import json
import re

llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENAI_API_KEY"),
    temperature=0,
    max_tokens=200
)

INTENTS = [
    "greeting",
    "calculation",
    "explanation",
    "recall",
    "finance_chat",
    "calc_and_explain",
    "out_of_scope"
]


def llm_route(state):
    """
    LLM-based intent router with deterministic overrides.
    """

    prompt = f"""
You are an intent classification system for a finance advisor chatbot.

Choose ONE intent from this list:
{INTENTS}

Rules:
- Respond with ONLY valid JSON
- Do NOT explain
- Do NOT add extra text

Definitions:
- greeting: hi, hello, small talk
- calculation: asking how much to invest or calculate something
- explanation: asking why or explanation
- recall: asking what the user already shared (income, expense, age, etc.)
- finance_chat: general finance discussion
- out_of_scope: unrelated to finance

Conversation context:
Age: {state.get("age")}
Income: {state.get("income")}
Expense: {state.get("expense")}
Goal: {state.get("goal")}

User message:
"{state['user_input']}"

Return format:
{{"intent": "<one_of_the_allowed_intents>"}}
"""

    # ---------- LLM INTENT ----------
    try:
        response = llm.invoke(prompt)
        raw = response.content.strip()

        raw = re.sub(r"^```json|```$", "", raw).strip()
        data = json.loads(raw)

        intent = data.get("intent")

        if intent not in INTENTS:
            raise ValueError("Invalid intent")

    except Exception as e:
        print("⚠️ Router LLM failed:", e)
        intent = "out_of_scope"

    # ---------- INTENT PRECEDENCE (CRITICAL FIX) ----------

    # 1️⃣ Recall must NEVER be overridden
    if intent == "recall":
        pass

    # 2️⃣ Explanation must NEVER be overridden
    elif intent == "explanation":
        pass

    # 3️⃣ Explicit calculation request
    elif intent == "calculation":
        pass

    # 4️⃣ Auto-calculate ONLY if user is not asking something else
    elif (
        state.get("age") is not None and
        state.get("income") is not None and
        state.get("expense") is not None and
        state.get("goal") is not None
    ):
        intent = "calculation"

    # else: keep LLM decision (finance_chat, greeting, out_of_scope)

    state["intent"] = intent
    return state
