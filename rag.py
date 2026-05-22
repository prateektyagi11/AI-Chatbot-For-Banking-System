from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_community.vectorstores import Chroma

from langchain_community.embeddings import (
SentenceTransformerEmbeddings
)

from langchain_community.document_loaders import (
TextLoader,
PyPDFLoader
)


embedding = SentenceTransformerEmbeddings(
model_name="all-MiniLM-L6-v2"
)


def ingest_file(path):

    loader = (
        PyPDFLoader(path)
        if path.endswith(".pdf")
        else TextLoader(path)
    )

    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(
        docs
    )

    db = Chroma.from_documents(
        chunks,
        embedding,
        persist_directory="./chroma_db"
    )

    db.persist()


def retrieve(query):

    db = Chroma(
persist_directory="./chroma_db",
embedding_function=embedding
)

    return db.similarity_search(
query,
k=3
)