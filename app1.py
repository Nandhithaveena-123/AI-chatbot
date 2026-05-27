import streamlit as st
import ollama

# Set the page title
st.title("My Local AI Chatbot 🤖")

# Initialize chat history to keep the conversation going
if "messages" not in st.session_state:
   st.session_state.messages = []

# Display previous messages from history
for message in st.session_state.messages:
   with st.chat_message(message["role"]):
       st.markdown(message["content"])

# Accept user input
if prompt := st.chat_input("Ask me anything..."):
   # Display the user's message
   with st.chat_message("user"):
       st.markdown(prompt)
   # Add user message to history
   st.session_state.messages.append({"role": "user", "content": prompt})

   # Get response from Ollama
   with st.chat_message("assistant"):
       stream = ollama.chat(
           model='llama3.2',
           messages=st.session_state.messages,
           stream=True
       )

       # Generator function to extract only the text content
       def stream_generator():
           for chunk in stream:
               if 'message' in chunk and 'content' in chunk['message']:
                   yield chunk['message']['content']

       # Display the streaming response
       response = st.write_stream(stream_generator())

   # Add assistant response to history
   st.session_state.messages.append({"role": "assistant", "content": response})