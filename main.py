import os

from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI

# Load environment variables
load_dotenv()


def main():
    # Check if getting env variable values or not
    # print(os.getenv("GOOGLE_API_KEY"))
    # OR
    # print(os.environ.get("GOOGLE_API_KEY"))
    print("Hello from Langchain-course!!")
    information = """
    Elon Reeve Musk (/ˈiːlɒn/ ⓘ EE-lon; born June 28, 1971) is an industrialist. He 
    is the chief executive officer (CEO) and largest shareholder of Tesla and SpaceX 
    and has been the wealthiest person in the world since 2025, briefly becoming the 
    only trillionaire (in terms of US dollars) in June 2026; as of November 2026, 
    Forbes estimates his net worth to be $849.7 billion.
    Born into the wealthy Musk family in Pretoria, South Africa, Musk emigrated to 
    Canada 
    in 1989; he has Canadian citizenship as his mother Maye was born there. He received 
    bachelor's degrees in 1997 from the University of Pennsylvania before moving to 
    California, United States, to pursue business ventures. In 1995, he co-founded 
    Zip2, 
    a web software company. Following its sale in 1999, he co-founded X.com, 
    an e-commerce payment system that merged with Confinity in March 2000 to form 
    PayPal. 
    Musk also became an American citizen in 2002.
    """

    summary_template = """given the information {information} given a person I want 
    you to create:
    1. A short summery
    2. Two interesting facts about them
    """

    summery_prompt_template = PromptTemplate(
        # Here information is defining the summary_template {information}
        input_variables=["information"],
        template=summary_template,
    )

    # llm = ChatOpenAI(model="gpt-5", temperature=0)
    llm = ChatOllama(model="deepseek-r1:latest", temperature=0)
    chain = summery_prompt_template | llm
    result = chain.invoke(input={"information": information})
    print(result.content)


if __name__ == "__main__":
    main()
