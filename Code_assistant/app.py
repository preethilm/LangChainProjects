import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_classic.chains import LLMChain
from langchain_classic.prompts import PromptTemplate
import os
from dotenv import load_dotenv
load_dotenv()

#Initialize the LLM
llm = ChatOpenAI(api_key=os.getenv("OPENAI_API_KEY"),model="gpt-4o", temperature=0.7)

#Define the prompt template for the AI assistant
prompt = PromptTemplate(input_variables=["code_task"],
                        template="""You are an professional coding assistant.Help the user to write code based on the task they provide :
                        {code_task} 
                        provide clean, well-commented code and explanation.
                        """)

#create the LLM chain with the defined prompt and LLM
chain = LLMChain(llm=llm, prompt=prompt)

#Streamlit app
st.title("AI Code Assistant")   
code_task = st.text_area("Ask the AI to help you with coding tasks.")
if st.button("Generate Code"):
    if code_task:
        response = chain.run({"code_task": code_task})
        st.subheader("AI Response:")
        st.code(response, language="python")
    else:
        st.warning("Please enter a coding task before generating code.")

