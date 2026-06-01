from langchain_community.vectorstores import Chroma

PERSIST_DIR = "vectordb"

def create_vector_store(chunks, embeddings):

    db = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=PERSIST_DIR
    )

    db.persist()

    return db

def load_vector_store(embeddings):

    db = Chroma(
        persist_directory=PERSIST_DIR,
        embedding_function=embeddings
    )

    return db