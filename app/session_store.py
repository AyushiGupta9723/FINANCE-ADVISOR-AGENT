import uuid

# Simple in-memory session store
SESSION_STORE = {}


def create_session():
    session_id = str(uuid.uuid4())
    SESSION_STORE[session_id] = {
        "age": None,
        "income": None,
        "expense": None,
        "goal": None,
        "history": [],
    }
    return session_id


def get_session(session_id):
    return SESSION_STORE.get(session_id)


def update_session(session_id, state):
    SESSION_STORE[session_id] = {
        "age": state.get("age"),
        "income": state.get("income"),
        "expense": state.get("expense"),
        "goal": state.get("goal"),
        "history": state.get("history", []),
    }
