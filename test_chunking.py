
from langchain_text_splitters import RecursiveCharacterTextSplitter
from studybuddy.loaders import load_all


# Load existing study documents
documents = load_all("data")

print(f"Original documents loaded: {len(documents)}")


# Compare different chunk sizes
chunk_settings = [
    (300, 60),
    (1000, 200),
    (2000, 400)
]


for chunk_size, overlap in chunk_settings:

    print("\n" + "=" * 55)
    print(f"CHUNK SIZE: {chunk_size}")
    print(f"OVERLAP: {overlap}")
    print("=" * 55)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=overlap
    )

    chunks = splitter.split_documents(documents)

    print(f"Total chunks generated: {len(chunks)}")

    # Inspect a few chunk boundaries
    for index, chunk in enumerate(chunks[:3], start=1):

        text = chunk.page_content.strip()

        print(f"\nChunk {index}")
        print("Characters:", len(text))
        print("Starts with:", repr(text[:100]))
        print("Ends with:", repr(text[-100:]))

        # Simple boundary check
        ends_with_punctuation = text.endswith(
            (".", "?", "!", ":", ";")
        )

        print(
            "Ends at likely sentence boundary:",
            ends_with_punctuation
        )
