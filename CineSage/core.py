from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import List, Optional
from langchain_core.output_parsers import PydanticOutputParser

load_dotenv()
from langchain_google_genai import ChatGoogleGenerativeAI
model = ChatGoogleGenerativeAI(model = "gemini-2.5-flash-lite")

class Movie(BaseModel):
    title: str
    release_date: Optional[int]
    genre: List[str]
    director: Optional[str]
    cast: List[str]
    rating: Optional[float]
    summary: str

parser = PydanticOutputParser(pydantic_object=Movie)



prompt = ChatPromptTemplate([
    ('system', """
    Extract movie information from the paragraph 
    {format_instructions}
    """),
    ("human", "{paragraph}")
])

para = input("give your prompt : ")
final_prompt = prompt.invoke(
    {"paragraph": para,
     'format_instructions': parser.get_format_instructions()}
)
response = model.invoke(final_prompt)
movie_data = parser.parse(response.content)

print(movie_data)