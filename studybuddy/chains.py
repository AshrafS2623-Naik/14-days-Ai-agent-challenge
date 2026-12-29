
import re
import time

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_text_splitters import RecursiveCharacterTextSplitter

from studybuddy.schemas import FlashcardSet, QuizSet
from studybuddy.llm import get_llm


# --------------------------------------------------
# MODEL SETUP
# --------------------------------------------------

llm = get_llm()


# --------------------------------------------------
# EXPLANATION CHAIN
# --------------------------------------------------

explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are StudyBuddy, an expert AI and Data Science tutor. "
        "All topics must be interpreted in the context of Artificial "
        "Intelligence, Machine Learning, and Large Language Models (LLMs). "
        "Explain topics to a {level} learner in under 120 words. "
        "Use technically accurate definitions and one relevant example. "
        "Do not interpret technical terms using unrelated meanings."
    ),
    ("human", "Explain {topic}.")
])

explain_chain = (
    explain_prompt
    | llm
    | StrOutputParser()
)


# --------------------------------------------------
# REVISION CHAIN
# --------------------------------------------------

revision_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an expert academic revision assistant. "
        "Create exactly 3 concise, technically accurate bullet points. "
        "Preserve important concepts from the explanation. "
        "Do not introduce unsupported facts or assumptions. "
        "Do not invent limitations, risks, or benefits. "
        "For LLM context windows, explain the token capacity "
        "available for processing context, not a software interface. "
        "Never claim that a larger context window inherently causes overfitting."
    ),
    (
        "human",
        "Create revision points from this explanation:\n\n{text}"
    )
])

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | revision_prompt
    | llm
    | StrOutputParser()
)


# --------------------------------------------------
# FLASHCARD GENERATION
# --------------------------------------------------

def make_flashcards(topic):
    """Generate exactly five structured flashcards."""

    card_maker = llm.with_structured_output(FlashcardSet)

    result = card_maker.invoke(
        f"Create exactly 5 beginner-friendly flashcards about {topic}."
    )

    return result


# --------------------------------------------------
# QUIZ GENERATION
# --------------------------------------------------

def make_quiz(topic):
    """Generate three structured quiz questions."""

    quiz_maker = llm.with_structured_output(QuizSet)

    result = quiz_maker.invoke(
        f"""
        Create exactly 3 beginner-friendly quiz questions about {topic}.
        Each question must have exactly 4 options.
        Provide the correct option index from 0 to 3.
        """
    )

    return result


# --------------------------------------------------
# DOCUMENT SUMMARISATION - STUFF
# --------------------------------------------------

summary_prompt = ChatPromptTemplate.from_template("""
You are StudyBuddy, an accurate academic summarisation assistant.

Summarise the following document for a student.

Rules:
- Use exactly 5 concise bullet points.
- Preserve important concepts and findings.
- Use simple, understandable language.
- Do not add facts that are missing from the source.
- Do not guess when the extracted text is unclear.
- Mention important limitations if the source includes them.

DOCUMENT:
{text}
""")

# Stuff sends the entire short document in one request.
summarise_chain = (
    summary_prompt
    | llm
    | StrOutputParser()
)


# --------------------------------------------------
# MAP-REDUCE PROMPTS
# --------------------------------------------------

map_prompt = ChatPromptTemplate.from_template("""
You are StudyBuddy, an academic research assistant.

Summarise this section of a research document.

Instructions:
- Preserve its important concepts, arguments and findings.
- Use 3-5 concise bullet points.
- Keep technical terms accurate.
- Do not invent information.
- Do not guess missing or corrupted text.
- Avoid repeating information unnecessarily.

DOCUMENT SECTION:
{text}
""")

map_chain = (
    map_prompt
    | llm
    | StrOutputParser()
)


reduce_prompt = ChatPromptTemplate.from_template("""
You are StudyBuddy, an academic revision assistant.

The following are summaries of different sections
of the same document.

Combine them into one coherent summary.

Instructions:
- Write exactly 5 concise bullet points.
- Remove repeated information.
- Preserve the main arguments and findings.
- Keep important technical terms.
- Do not introduce unsupported facts.
- Do not claim that the document says something
  when the supplied summaries do not support it.

SECTION SUMMARIES:
{text}
""")

reduce_chain = (
    reduce_prompt
    | llm
    | StrOutputParser()
)


# --------------------------------------------------
# DOCUMENT PREPARATION
# --------------------------------------------------

def _combine_documents(documents):
    """Combine document text while retaining source information."""

    parts = []

    for document in documents:

        if not document.page_content.strip():
            continue

        source = document.metadata.get(
            "display_source",
            document.metadata.get("source", "Unknown source")
        )

        page = document.metadata.get("page_label")

        header = f"Source: {source}"

        if page:
            header += f" | Page: {page}"

        parts.append(
            f"{header}\n{document.page_content}"
        )

    if not parts:
        raise ValueError(
            "No readable document content found."
        )

    return "\n\n".join(parts)


# --------------------------------------------------
# RATE-LIMIT HANDLING
# --------------------------------------------------

def invoke_with_rate_limit(chain, payload, max_retries=5):
    """
    Retry an LLM request when Groq returns a rate-limit error.

    Uses the retry duration supplied in the error message
    whenever that information is available.
    """

    last_error = None

    for attempt in range(max_retries):

        try:
            return chain.invoke(payload)

        except Exception as error:

            message = str(error)
            error_lower = message.lower()

            # Do not retry unrelated errors.
            if (
                "429" not in message
                and "rate_limit" not in error_lower
                and "rate limit" not in error_lower
            ):
                raise

            last_error = error

            # Stop after the final attempt.
            if attempt == max_retries - 1:
                break

            # Extract Groq's suggested retry duration.
            match = re.search(
                r"try again in ([0-9.]+)s",
                message,
                re.IGNORECASE
            )

            if match:
                wait_time = float(match.group(1)) + 2

            else:
                wait_time = min(
                    20 * (attempt + 1),
                    60
                )

            print(
                f"Rate limit reached. "
                f"Retrying in {wait_time:.1f} seconds. "
                f"Attempt {attempt + 1}/{max_retries}"
            )

            time.sleep(wait_time)

    raise RuntimeError(
        f"LLM request failed after {max_retries} attempts "
        f"because of rate limits. Last error: {last_error}"
    ) from last_error


# --------------------------------------------------
# MAP-REDUCE SUMMARISATION
# --------------------------------------------------

def summarise_map_reduce(documents):
    """
    Summarise long documents using Map-Reduce.

    Map:
        Split the document and summarise each chunk.

    Reduce:
        Combine all chunk summaries into one final summary.

    Processes chunks sequentially to reduce Groq TPM errors.
    """

    text = _combine_documents(documents)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=12000,
        chunk_overlap=400
    )

    chunks = splitter.split_text(text)

    if not chunks:
        raise ValueError("No readable chunks found.")

    print(f"\nTotal chunks: {len(chunks)}")

    summaries = []

    # MAP: Summarise one chunk at a time.
    for index, chunk in enumerate(chunks, start=1):

        print(
            f"\nProcessing chunk {index}/{len(chunks)}..."
        )

        summary = invoke_with_rate_limit(
            map_chain,
            {"text": chunk}
        )

        summaries.append(summary)

        print(
            f"Processed {index}/{len(chunks)} chunks."
        )

    # REDUCE: Combine all individual summaries.
    combined = "\n\n".join(summaries)

    print("\nCombining chunk summaries...")

    final_summary = invoke_with_rate_limit(
        reduce_chain,
        {"text": combined}
    )

    print("\nMap-Reduce summarisation completed.")

    return final_summary


# --------------------------------------------------
# MAIN DOCUMENT SUMMARISATION FUNCTION
# --------------------------------------------------

def summarise_documents(documents, method="stuff"):
    """
    Select the summarisation method.

    stuff:
        Suitable for shorter documents.

    map_reduce:
        Suitable for longer documents.
    """

    if not documents:
        raise ValueError("No documents were provided.")

    if method == "stuff":

        text = _combine_documents(documents)

        return invoke_with_rate_limit(
            summarise_chain,
            {"text": text}
        )

    elif method == "map_reduce":

        return summarise_map_reduce(documents)

    else:

        raise ValueError(
            "Method must be 'stuff' or 'map_reduce'."
        )
