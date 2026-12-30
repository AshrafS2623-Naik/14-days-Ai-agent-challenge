from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


DEFAULT_CHUNK_SIZE = 1000
DEFAULT_CHUNK_OVERLAP = 200
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

DEFAULT_COLLECTION_NAME = "studybuddy"
DEFAULT_PERSIST_DIRECTORY = "chroma_db"


def split_docs(
    docs,
    chunk_size=DEFAULT_CHUNK_SIZE,
    chunk_overlap=DEFAULT_CHUNK_OVERLAP,
):
    if not docs:
        raise ValueError("No documents provided for splitting.")

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero.")

    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError("Chunk overlap must be smaller than chunk size.")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", " ", ""],
    )

    return splitter.split_documents(docs)


def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL
    )


def build_index(
    docs=None,
    data_dir="data",
    persist_directory=DEFAULT_PERSIST_DIRECTORY,
    collection_name=DEFAULT_COLLECTION_NAME,
):
    if docs is None:
        from studybuddy.loaders import load_all
        docs = load_all(folder=data_dir)

    if not docs:
        raise ValueError("No documents found to index.")

    store = Chroma(
        collection_name=collection_name,
        embedding_function=get_embeddings(),
        persist_directory=persist_directory,
    )

    existing = store.get(limit=1)

    # Avoid adding duplicate chunks when the index already exists.
    if existing.get("ids"):
        return store

    chunks = split_docs(docs)

    if not chunks:
        raise ValueError("Document splitting produced no chunks.")

    store.add_documents(chunks)

    return store


def get_retriever(
    store,
    k=4,
    search_type="similarity",
    fetch_k=20,
):
    if k <= 0:
        raise ValueError("k must be greater than zero.")

    if search_type not in {"similarity", "mmr"}:
        raise ValueError(
            "search_type must be 'similarity' or 'mmr'."
        )

    search_kwargs = {"k": k}

    if search_type == "mmr":
        search_kwargs["fetch_k"] = max(fetch_k, k)

    return store.as_retriever(
        search_type=search_type,
        search_kwargs=search_kwargs,
    )