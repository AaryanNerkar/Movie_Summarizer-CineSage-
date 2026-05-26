import os
from typing import List, Optional

from dotenv import find_dotenv, load_dotenv
from pydantic import BaseModel, Field, ValidationError
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import ChatMistralAI

load_dotenv(find_dotenv(usecwd=True))


def _clean_env_value(value: Optional[str]) -> Optional[str]:
    if value is None:
        return None
    return value.strip().strip('"').strip("'")


class Movie(BaseModel):
    movie_name: str = Field(description="Movie name")
    actors: List[str] = Field(description="Actors")
    genres: List[str] = Field(description="Genres")
    story_summary: str = Field(description="Short story summary")


MISTRAL_API_KEY = _clean_env_value(os.environ.get("MISTRAL_API_KEY"))
MISTRAL_MODEL = _clean_env_value(os.environ.get("MISTRAL_MODEL")) or "mistral-small-2506"

if MISTRAL_API_KEY:
    model = ChatMistralAI(model=MISTRAL_MODEL)
else:
    model = None

parser = PydanticOutputParser(pydantic_object=Movie)

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are an expert movie information extraction assistant.

Your task is to analyze a movie description and extract structured movie information.

Rules:
1. Extract information only from the provided movie description.
2. Do not invent or assume facts that are not present.
3. If a field cannot be determined, return an appropriate null/empty value according to the schema.
4. Identify the movie name.
5. Identify the main actors mentioned.
6. Identify the movie genre(s).
7. Create a concise story summary by retaining only the main plot points.
8. Remove unnecessary details, repetitions, and side plots.
9. Do not provide reviews, ratings, opinions, or recommendations.
10. Follow the output schema exactly.

{format_instructions}
"""
    ),
    (
        "human",
        """
Movie Description:

{paragraph}
"""
    ),
])


def analyze_movie(paragraph: str) -> Movie:
    if not paragraph or not paragraph.strip():
        raise ValueError("Movie description cannot be empty.")

    if model is None:
        raise EnvironmentError(
            "Missing MISTRAL_API_KEY. Set it in .env or in your environment before running the app."
        )

    prompt_value = prompt.invoke(
        {
            "paragraph": paragraph,
            "format_instructions": parser.get_format_instructions(),
        }
    )

    llm_result = model.generate_prompt([prompt_value])
    text = llm_result.generations[0][0].text

    try:
        return parser.parse(text)
    except ValidationError as exc:
        raise ValueError(
            f"Unable to parse model output.\nOutput:\n{text}\n\nParser error:\n{exc}"
        ) from exc
