""" 
This code is used to read a PDF document, convert its text into AI-searchable vectors, and store them in a vector database so your application can quickly find relevant answers from the document.
"""
from tools.vector_store import load_vector

db = load_vector()

def retrieve_docs(state):
    docs = db.similarity_search(state["query"], k=2)
    state["retrieved_text"] = docs[0].page_content
    return state