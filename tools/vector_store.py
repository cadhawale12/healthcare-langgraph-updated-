from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_community.document_loaders import PyPDFLoader

def load_vector():
    loader = PyPDFLoader("data/policy.pdf")
    docs = loader.load()

    db = FAISS.from_documents(docs, OpenAIEmbeddings())
    return db