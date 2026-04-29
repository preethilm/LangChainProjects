from langchain_openai import OpenAI
from langchain_classic.chains import LLMChain
from langchain_classic.prompts import PromptTemplate
import os
from dotenv import load_dotenv

load_dotenv()

llm = OpenAI(api_key=os.getenv("OPENAI_API_KEY"), temperature=0.7)

prompt = PromptTemplate(input_variables=["user_input"],
                         template="""You are an helpful AI Asssistant.
                          User Says: {user_input} 
                          your response: """)

chain = LLMChain(llm=llm, prompt=prompt)

if __name__ == "__main__":
    user_input = input("What do you want to ask the AI? ")
    response = chain.run({"user_input": user_input})
    print("AI Response: ", response)