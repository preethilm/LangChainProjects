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
prompt = PromptTemplate(input_variables=["resume_text","job_title","company_name"],
                        template="""You are an professional cover letter assistant.
                        write a professional cover letter for the following job application details:                       
                        Job Title: {job_title}
                        Company Name: {company_name}
                        use the following resume information to write the cover letter:
                        Resume Text: {resume_text}                      
                        Keep the tone formal but friendly. Highlight relevant skills and enthusiasm for the role and company.
                       """)
#Create the LLM chain with the defined prompt and LLM
chain = LLMChain(llm=llm, prompt=prompt)
#Streamlit app
st.title("AI Cover Letter Assistant")
resume = st.file_uploader("Or upload your resume file (txt or pdf).", type=["txt", "pdf"])
job_title = st.text_input("Enter the job title you are applying for.")
company_name = st.text_input("Enter the company name you are applying to.") 
if st.button("Generate Cover Letter"):
  if not resume or not job_title or not company_name:
    st.warning("Please provide all the required information (resume, job title, and company name) before generating the cover letter.")
  else:
    #extract text from the uploaded resume file
    if resume.type == "text/plain": 
        resume_text = resume.read().decode("utf-8") 
    elif resume.type == "application/pdf":
        import PyPDF2
        pdf_reader = PyPDF2.PdfReader(resume)
        resume_text = ""
        for page in pdf_reader.pages:
            resume_text += page.extract_text()
    else:
        st.error("Unsupported file type. Please upload a txt or pdf file.")
        resume_text = ""
#Run the LLM chain with the extracted resume text and job application details
response = chain.run({"resume_text": resume_text, "job_title": job_title,   "company_name": company_name})
st.subheader("Generated Cover Letter:")      

st.text(response)