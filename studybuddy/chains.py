
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.schemas import FlashcardSet, QuizSet
from studybuddy.llm import get_llm

llm = get_llm()

# STEP 1: Explanation prompt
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

# Build explanation chain
explain_chain = (
    explain_prompt
    | llm
    | StrOutputParser()
)

# STEP 2: Revision prompt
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
    ("human", "Create revision points from this explanation:\n\n{text}")
])

# Build two-step study workflow
study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | revision_prompt
    | llm
    | StrOutputParser()
)
def make_flashcards(topic):
    card_maker = llm.with_structured_output(FlashcardSet)

    result = card_maker.invoke(
        f"Create exactly 5 beginner-friendly flashcards about {topic}."
    )

    return result


def make_quiz(topic):
    quiz_maker = llm.with_structured_output(QuizSet)

    result = quiz_maker.invoke(
        f"""Create exactly 3 beginner-friendly quiz questions about {topic}.
        Each question must have exactly 4 options.
        Provide the correct option index from 0 to 3."""
    )

    return result