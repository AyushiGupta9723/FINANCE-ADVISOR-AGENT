from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT_DIR))

from langgraph.graph import StateGraph
from graph.state import AdvisorState

# Agents (KEEP YOUR ORIGINAL NAMES)
from agents.llm_router import llm_route
from agents.entity_extractor import extract_entities
from agents.conversation import chat_reply
from agents.guardrail import reject_query
from agents.calculator import run_calculator
from agents.rag_agent import run_rag
from agents.calculator_rag import run_calculation_and_explanation
from agents.recall_agent import recall_agent


# ---------------- GRAPH DEFINITION ----------------

workflow = StateGraph(AdvisorState)

# ✅ ADD EACH NODE EXACTLY ONCE
workflow.add_node("entity_extractor", extract_entities)
workflow.add_node("router", llm_route)
workflow.add_node("conversation", chat_reply)
workflow.add_node("calculator", run_calculator)
workflow.add_node("rag", run_rag)
workflow.add_node("calc_rag", run_calculation_and_explanation)
workflow.add_node("guardrail", reject_query)
workflow.add_node("recall", recall_agent)

# ✅ ENTRY
workflow.set_entry_point("entity_extractor")

# ✅ FLOW
workflow.add_edge("entity_extractor", "router")

workflow.add_conditional_edges(
    "router",
    lambda s: s["intent"],
    {
        "greeting": "conversation",
        "finance_chat": "conversation",
        "calculation": "calculator",
        "explanation": "rag",
        "calc_and_explain": "calc_rag",
        "recall": "recall",
        "out_of_scope": "guardrail",
    }
)

graph = workflow.compile()
