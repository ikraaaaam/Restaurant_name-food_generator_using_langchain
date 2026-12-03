"""Restaurant name + menu generator, rewritten for current LangChain (1.x).

The original version used the pre-0.1 LangChain API (``langchain.llms``,
``LLMChain``, ``SequentialChain``) and read the OpenAI key from a
``secret_key.py`` module that no longer exists, so it could not run at all.

This version uses LCEL (LangChain Expression Language) with
``langchain-openai``: two small chains run in sequence, exactly like before.

Setup: copy ``.env.example`` to ``.env`` and put your own OpenAI API key
in it. The key is never committed (``.env`` is gitignored).
Requires Python 3.11+ (``langchain-openai`` 1.8 dropped Python 3.10).
"""

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

name_prompt = ChatPromptTemplate.from_template(
    "I want to open a restaurant for {cuisine} food. "
    "Suggest a fancy name for this. Reply with only the restaurant name."
)
menu_prompt = ChatPromptTemplate.from_template(
    "Suggest some menu items for {restaurant_name}. "
    "Return it as a comma separated string."
)

# Chain 1: cuisine -> restaurant name. Chain 2: restaurant name -> menu items.
name_chain = name_prompt | llm | StrOutputParser()
menu_chain = menu_prompt | llm | StrOutputParser()


def generate_restaurant_name_and_items(cuisine):
    """Return {'restaurant_name': str, 'menu_items': str} for a cuisine."""
    restaurant_name = name_chain.invoke({"cuisine": cuisine}).strip()
    menu_items = menu_chain.invoke({"restaurant_name": restaurant_name}).strip()
    return {"restaurant_name": restaurant_name, "menu_items": menu_items}


if __name__ == "__main__":
    print(generate_restaurant_name_and_items("Italian"))
