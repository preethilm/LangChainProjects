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
prompt = PromptTemplate(input_variables=["role","job_description"],
                        template="""You are a senior technical interviewer.
                        Given this job role :{role}
                        and this job description: {job_description}
                        Generate 5 technical interview questions that are relevant to the role and job description.
                        Include questions that test technical skills, problem-solving abilities, and understanding of key concepts related to the role.
                        DO NOT include any situational or behavioral questions.

                        For each question, provide a sample answer.

                        Number them 1 to 5 and format the output as follows:
                        Question: [Question text]
                        Sample Answer: [Sample answer text]
                       """)

#create the LLM chain with the defined prompt and LLM
chain = LLMChain(llm=llm, prompt=prompt)

#Streamlit app
st.title("AI Mock Interview Practice")
role = st.text_input("Job Role e.g. Software Engineer, Data Scientist, etc.")
job_description = st.text_area("Enter the job description for the role.")
if st.button("Generate Interview Questions"):
    if not role or not job_description:
        st.warning("Please enter both the job role and job description before generating interview questions.")
    else:
        response = chain.run({"role": role, "job_description": job_description})
        st.subheader("Generated Interview Questions and Sample Answers:")
        st.text(response)

