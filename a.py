
import os
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import Chatgroq


llm=ChatGroq(
    model=os.getenv("MODEL_NAME", "openai/gpt-oss-20b"),
    
)
temperature=0
api_key=os.getenv("GROQ_KEY", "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")


st.title("AI Mini Chatbot")
topic = st.text_input("Enter your topic:")
level=st.selectbox("Select your level:", ["Beginner", "Intermediate", "Advanced"])

if st.button("Explain the topic"):
       if topic.strip():
           prompt=f""" You are an experienced technical trainer and you have to explain a topic to a student
       Explain {topic} to a {level} student in simple terms. Provide examples and practical applications where possible.
       
       
       Include:
       
       1.A simple explanation of the topic.
       2.A real worls analogy to help the student understand the concept.
       3.A python code example to demonstrate the concept.
       4.One industry use case where this concept is applied.
       
       use simple english"""

       response = llm.invoke(prompt)
       st.write(response)
else:
       st.warning("Please enter a topic to explain.") 