from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.llms import Ollama

from config import *
from memory import ConversationMemory

memory = ConversationMemory()

embeddings = HuggingFaceEmbeddings(
    model_name=EMBEDDING_MODEL
)

vector_db = FAISS.load_local(
    VECTOR_DB_PATH,
    embeddings,
    allow_dangerous_deserialization=True
)

llm = Ollama(model=MODEL_NAME)


def retrieve_docs(query):

    docs = vector_db.similarity_search_with_score(
        query,
        k=TOP_K
    )

    filtered = []

    for doc, score in docs:
        if score < SIMILARITY_THRESHOLD:
            filtered.append(doc)

    return filtered


def generate_answer(query):

    docs = retrieve_docs(query)

    conversation_context = memory.get_context()

    if docs:

        context = "\n\n".join([d.page_content for d in docs])

        prompt = f"""
You are an enterprise IT assistant.

Answer using the provided company documentation.

Conversation:
{conversation_context}

Documentation:
{context}

Question:
{query}

Rules:
- Prefer company documentation.
- If not available, answer using general IT knowledge.

Answer:
"""

        answer = llm.invoke(prompt)

        sources = [d.metadata.get("source", "unknown") for d in docs]

    else:

        prompt = f"""
You are an IT expert assistant.

Conversation:
{conversation_context}

Question:
{query}

Answer clearly.
"""

        answer = llm.invoke(prompt)

        sources = []

    memory.add(query, answer)

    return answer, sources