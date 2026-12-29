

import os
import tempfile
from pathlib import Path

# Set this before importing web loaders
os.environ.setdefault(
    "USER_AGENT",
    "StudyBuddy-AI-Document-Research/1.0"
)

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    WebBaseLoader
)


def load_file(file_path):
    """Load a PDF or TXT file as LangChain Documents."""

    path = Path(file_path)
    extension = path.suffix.lower()

    if extension == ".pdf":
        documents = PyPDFLoader(str(path)).load()

    elif extension == ".txt":
        documents = TextLoader(
            str(path),
            encoding="utf-8-sig"
        ).load()

    else:
        raise ValueError(
            f"Unsupported file type: {extension}"
        )

    return documents


def load_all(folder="data"):
    """Load every PDF and TXT file from a folder."""

    folder = Path(folder)

    if not folder.exists():
        raise FileNotFoundError(
            f"Folder not found: {folder}"
        )

    documents = []

    for file_path in sorted(folder.iterdir()):
        if file_path.is_file() and file_path.suffix.lower() in {
            ".pdf", ".txt"
        }:
            documents.extend(load_file(file_path))

    return documents


def load_uploaded_file(uploaded_file):
    """Load a file uploaded through Streamlit."""

    suffix = Path(uploaded_file.name).suffix.lower()

    if suffix not in {".pdf", ".txt"}:
        raise ValueError("Only PDF and TXT files are supported.")

    temporary_path = None

    try:
        with tempfile.NamedTemporaryFile(
            suffix=suffix,
            delete=False
        ) as temp_file:
            temp_file.write(uploaded_file.getvalue())
            temporary_path = temp_file.name

        documents = load_file(temporary_path)

        # Replace temporary paths with the original filename
        for document in documents:
            document.metadata["source"] = uploaded_file.name

        return documents

    finally:
        if temporary_path and os.path.exists(temporary_path):
            os.remove(temporary_path)


def load_web_page(url):
    """Load a public web page."""

    if not url.startswith(("http://", "https://")):
        raise ValueError("Enter a valid HTTP or HTTPS URL.")

    loader = WebBaseLoader(web_path=url)

    return loader.load()



def load_all(folder):
    """Load every PDF and TXT file from a folder."""

    folder = Path(folder)

    if not folder.exists():
        raise FileNotFoundError(f"Folder not found: {folder}")

    documents = []

    for file_path in sorted(folder.iterdir()):

        if file_path.suffix.lower() == ".pdf":
            loader = PyPDFLoader(str(file_path))
            documents.extend(loader.load())

        elif file_path.suffix.lower() == ".txt":
            loader = TextLoader(
                str(file_path),
                encoding="utf-8"
            )
            documents.extend(loader.load())

    return documents


def load_web_page(url):
    """Load content from a web page."""

    loader = WebBaseLoader(web_path=url)
    return loader.load()
