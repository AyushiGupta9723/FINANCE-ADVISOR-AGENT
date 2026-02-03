from sqlalchemy import text
import uuid


def create_conversation(db):
    conversation_id = uuid.uuid4()

    db.execute(
        text("INSERT INTO conversations (id) VALUES (:id)"),
        {"id": conversation_id}
    )

    db.execute(
        text("INSERT INTO user_memory (conversation_id) VALUES (:id)"),
        {"id": conversation_id}
    )

    db.commit()
    return conversation_id

def save_message(db, conversation_id, role, content):
    print("💾 SAVING:", role, content)

    db.execute(
        text("""
            INSERT INTO chat_messages (conversation_id, role, content)
            VALUES (:cid, :role, :content)
        """),
        {
            "cid": conversation_id,
            "role": role,
            "content": content
        }
    )
    db.commit()



def load_memory(db, conversation_id):
    result = db.execute(
        text("""
            SELECT age, income, expense, goal
            FROM user_memory
            WHERE conversation_id = :cid
        """),
        {"cid": conversation_id}
    ).fetchone()

    if result is None:
        return {}

    return {
        "age": result[0],
        "income": result[1],
        "expense": result[2],
        "goal": result[3],
    }


def update_memory(db, conversation_id, state):
    db.execute(
        text("""
            UPDATE user_memory
            SET age=:age,
                income=:income,
                expense=:expense,
                goal=:goal,
                updated_at=NOW()
            WHERE conversation_id=:cid
        """),
        {
            "cid": conversation_id,
            "age": state.get("age"),
            "income": state.get("income"),
            "expense": state.get("expense"),
            "goal": state.get("goal"),
        }
    )
    db.commit()
