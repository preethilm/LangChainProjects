import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_classic.chains import LLMChain
from langchain_classic.prompts import PromptTemplate
import os
from dotenv import load_dotenv
load_dotenv()

#initialize the LLM
llm = ChatOpenAI(api_key=os.getenv("OPENAI_API_KEY"),model="gpt-4o", temperature=0.7)
#define the prompt template for the AI assistant
prompt = PromptTemplate(input_variables=["bullet_points"],
                        template="""You are an professional email assistant.Using the following bullet points, 
                        help the user to write an professional friendly email:
                        {bullet_points} 
                        provide a email with greetings, well-structured and greeting.
                        """)
#create the LLM chain with the defined prompt and LLM
chain = LLMChain(llm=llm, prompt=prompt)
#Streamlit app
st.title("AI Email Assistant")  
bullet_points = st.text_area("Enter the bullet points for the email.")
if st.button("Generate Email"): 
    if bullet_points:
        response = chain.run({"bullet_points": bullet_points})
        st.subheader("AI Response:")
        st.text(response)
    else:        
        st.warning("Please enter bullet points before generating the email.")