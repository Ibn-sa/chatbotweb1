import streamlit as st
import requests
import json

st.set_page_config(
    page_title="Buddy - Your Personal Chatbot",
    page_icon="",
    layout="wide"
)

# Custom CSS for better UI
st.markdown("""
    <style>
    .stTextInput>div>div>input {
        border-radius: 20px;
        padding: 10px 15px;
    }
    .stButton>button {
        width: 100%;
        border-radius: 20px;
        background-color: #4CAF50;
        color: white;
        font-weight: bold;
    }
    .chat-message {
        padding: 10px 15px;
        border-radius: 15px;
        margin-bottom: 10px;
        max-width: 80%;
    }
    .user-message {
        background-color: #e3f2fd;
        margin-left: 20%;
    }
    .bot-message {
        background-color: #f1f1f1;
        margin-right: 20%;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state for chat history
if 'messages' not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi there! I'm Buddy, your personal assistant. How can I help you today?"}
    ]

# Display chat messages
st.title("🤖 Buddy - Your Personal Chatbot")
st.write("Chat with Buddy about anything!")

# Display chat messages from history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Type your message here..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        
        # Here you would typically call your Flask API
        # For now, we'll use a simple response
        try:
            # In a real deployment, you would call your Flask API like this:
            # response = requests.post('http://localhost:5000/api/chat', 
            #                       json={'message': prompt})
            # bot_response = response.json().get('response', 'Sorry, I had trouble understanding that.')
            
            # For demo purposes, we'll use a simple response
            bot_response = f"I received your message: {prompt}. In a real deployment, I would process this with my AI!"
            
            # Simulate streaming the response
            full_response = ""
            for chunk in bot_response.split():
                full_response += chunk + " "
                message_placeholder.markdown(full_response + "▌")
            message_placeholder.markdown(full_response)
            
        except Exception as e:
            message_placeholder.error(f"Error: {str(e)}")
    
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": bot_response})

