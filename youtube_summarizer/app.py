import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_classic.chains import LLMChain
from langchain_classic.prompts import PromptTemplate
from youtube_transcript_api import YouTubeTranscriptApi
from urllib.parse import urlparse, parse_qs
import os
from dotenv import load_dotenv
load_dotenv()
#Initialize the LLM
llm = ChatOpenAI(api_key=os.getenv("OPENAI_API_KEY"),model="gpt-4o", temperature=0.7)
#Define the prompt template for youtube video transcript summarization
prompt = PromptTemplate(input_variables=["video_transcript"], 
                        template="""you are an expert video summarizer. Here is a video transcript: {video_transcript}
                       
                        Please generate a clear, concise summary of main topics and context :""")
#create the LLM chain with the defined prompt and LLM
chain = LLMChain(llm=llm, prompt=prompt)
#Streamlit app
st.title("YouTube Video Summarizer")
video_url = st.text_input("Enter the YouTube video URL:")

#get video id from the youtube url
def get_video_id(url):
    parsed_url = urlparse(url)
    if(parsed_url.hostname == 'youtu.be'):
        return parsed_url.path[1:]
    elif(parsed_url.hostname in ('www.youtube.com', 'youtube.com')):
        query = parse_qs(parsed_url.query)
        return query.get('v', [None])[0]
    else:
        return None
    
def get_transcript(video_id):
    ytt_api = YouTubeTranscriptApi()    
    # Fetch transcript list
    transcript_list = ytt_api.list(video_id)
    # Try to get English transcript
    transcript = transcript_list.find_transcript(['en'])
    # Fetch actual transcript data
    fetched = transcript.fetch()
    text = " ".join([item.text for item in fetched])
    return text
    
if st.button("Summarize Video"):
    if video_url:
        video_id = get_video_id(video_url)
        st.write(f"Extracted Video ID: {video_id}")  # Debugging line to check video ID extraction
        if video_id:
            try:
                video_transcript = get_transcript(video_id)
                response = chain.run({"video_transcript": video_transcript})
                st.subheader("Video Summary:")
                st.text(response)
            except Exception as e:
                st.error(f"Error fetching transcript: {e}")
        else:
            st.error("Invalid YouTube URL. Please enter a valid URL.")
    else:
        st.warning("Please enter a YouTube video URL before summarizing.")

