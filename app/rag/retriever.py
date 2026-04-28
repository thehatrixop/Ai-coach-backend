import os 
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

def get_relevant_docs(query: str, index_path: str):
    if index_path is None or not os.path.exists(index_path):
        return []

    vector_store = FAISS.load_local(
        index_path,
        embedding_model,
        allow_dangerous_deserialization=True
    )

    docs = vector_store.similarity_search(query, k=3)

    return [doc.page_content for doc in docs]