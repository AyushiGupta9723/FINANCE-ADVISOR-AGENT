from fastapi import APIRouter
from app.schemas import ChatRequest
from db.database import SessionLocal
from db.crud import (
    create_conversation,
    save_message,
    load_memory,
    update_memory
)
from graph.workflow import graph

router = APIRouter()


@router.post("/chat")
def chat(req: ChatRequest):
    print("🔥 /chat endpoint HIT")

    db = SessionLocal()

    # 1️⃣ Create or reuse conversation
    if req.conversation_id is None:
        conversation_id = create_conversation(db)
        print("🆕 New conversation:", conversation_id)
    else:
        conversation_id = req.conversation_id
        print("♻️ Existing conversation:", conversation_id)

    # 2️⃣ Load memory from DB
    memory = load_memory(db, conversation_id)
    print("🧠 Loaded memory:", memory)

    # 3️⃣ Build LangGraph state
    state = {
        "user_input": req.message,
        **memory,
        "conversation_id": conversation_id
    }

    # 4️⃣ SAVE USER MESSAGE ✅
    save_message(db, conversation_id, "user", req.message)

    # 5️⃣ Run LangGraph
    result = graph.invoke(state)

    # 6️⃣ SAVE ASSISTANT MESSAGE ✅
    save_message(db, conversation_id, "assistant", result["response"])

    # 7️⃣ UPDATE MEMORY ✅
    update_memory(db, conversation_id, result)

    return {
        "conversation_id": conversation_id,
        "response": result["response"]
    }
