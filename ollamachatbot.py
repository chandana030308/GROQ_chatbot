import streamlit as st
import ollama
st.title("ollama chatbot")
prompt = st.text_input("Enter your prompt:")
if st.button("Ask any query"):
    response = ollama.chat(model="gemma3:1b",
                      messages=[{"role": "system", "content": "you are helpful assistant"}, {"role": "user", "content": prompt}])
    st.write(response["message"]["content"])