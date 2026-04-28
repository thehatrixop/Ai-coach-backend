import google.generativeai as genai
import os
from dotenv import load_dotenv
from app.rag.retriever import get_relevant_docs
from app.db.database import SessionLocal
from app.db.models import ChatHistory

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")


# ✅ Decide which index to use
def get_index_path(user_id: str):
    user_index = f"app/rag/indexes/{user_id}"
    default_index = "app/rag/indexes/default/index.faiss"

    if os.path.exists(user_index):
        return user_index
    elif os.path.exists(default_index):
        return default_index
    else:
        return None


def get_ai_response(user_message: str, user_id: int):
    try:
        db = SessionLocal()

        # ✅ Decide index FIRST
        index_path = get_index_path(str(user_id))

        # ✅ Retrieve context
        if index_path is None:
            context_docs = []
        else:
            context_docs = get_relevant_docs(user_message, index_path)

        # ✅ Build context
        if not context_docs:
            context = "No specific study material found. Answer clearly using general knowledge with explanation."
        else:
            context = "\n".join(context_docs)

        # ✅ Chat history
        history = db.query(ChatHistory)\
                    .filter(ChatHistory.user_id == user_id)\
                    .order_by(ChatHistory.id.desc())\
                    .limit(3)\
                    .all()

        history_text = ""
        for chat in reversed(history):
            history_text += f"User: {chat.message}\nAI: {chat.response}\n"

        # ✅ Prompt
        prompt = f"""
        You are a strict but helpful teacher.

        Previous conversation:
        {history_text}

        Study material context:
        {context}

        Current question:
        {user_message}
        """

        response = model.generate_content(prompt)
        ai_reply = response.text

        # ✅ Save chat
        new_chat = ChatHistory(
            user_id=user_id,
            message=user_message,
            response=ai_reply
        )

        db.add(new_chat)
        db.commit()

        return ai_reply

    except Exception as e:
        return f"Error: {str(e)}"