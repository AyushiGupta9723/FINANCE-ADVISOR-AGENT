from langchain_openai import ChatOpenAI
import os
import json
import re
import dotenv
dotenv.load_dotenv()


llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    temperature=0,
    max_tokens=300
)


def extract_entities(state):
    text = state["user_input"]

    prompt = f"""
Extract the following from the text.
Return ONLY valid JSON. No explanation. No markdown.

Fields:
- age (integer or null)
- income (integer or null, monthly)
- expense (integer or null, monthly)
- goal (string or null)

Text:
{text}
"""

    # ---------- LLM EXTRACTION ----------
    try:
        response = llm.invoke(prompt)
        raw = response.content.strip()

        # DEBUG (IMPORTANT)
        print("🔍 Entity extractor raw output:", raw)

        # Remove accidental markdown
        raw = re.sub(r"^```json|```$", "", raw).strip()

        data = json.loads(raw)

    except Exception as e:
        print("⚠️ LLM extraction failed:", e)
        data = {}

    # ---------- REGEX FALLBACK (CRITICAL) ----------
    if state.get("age") is None:
        m = re.search(r"(\d{2})\s*years?\s*old", text)
        if m:
            state["age"] = int(m.group(1))

    if state.get("income") is None:
        m = re.search(r"earning\s*(\d+)", text)
        if m:
            state["income"] = int(m.group(1))

    if state.get("expense") is None:
        m = re.search(r"expenses?\s*(\d+)", text)
        if m:
            state["expense"] = int(m.group(1))

    if state.get("goal") is None:
        if "retirement" in text.lower():
            state["goal"] = "retirement"

    # ---------- MERGE LLM DATA ----------
    for key in ["age", "income", "expense", "goal"]:
        if state.get(key) is None and data.get(key) is not None:
            state[key] = data[key]

    # FINAL DEBUG
    print("✅ Extracted state:", {
        "age": state.get("age"),
        "income": state.get("income"),
        "expense": state.get("expense"),
        "goal": state.get("goal"),
    })

    return state
