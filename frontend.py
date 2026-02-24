import streamlit as st
import requests
import json
from typing import Dict, Any
import time

# Configure Streamlit page
st.set_page_config(
    page_title="Titanic Dataset Chat Agent",
    page_icon="🚢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Backend API URL
BACKEND_URL = "http://localhost:8000"

def initialize_session_state():
    """Initialize session state variables."""
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    if 'session_id' not in st.session_state:
        st.session_state.session_id = f"session_{int(time.time())}"

def check_backend_health():
    """Check if the backend is running."""
    try:
        response = requests.get(f"{BACKEND_URL}/health", timeout=5)
        return response.status_code == 200
    except:
        return False

def get_example_questions():
    """Get example questions from the backend."""
    try:
        response = requests.get(f"{BACKEND_URL}/examples", timeout=5)
        if response.status_code == 200:
            return response.json().get("examples", [])
    except:
        pass
    return [
        "What percentage of passengers were male on the Titanic?",
        "Show me a histogram of passenger ages",
        "What was the average ticket fare?",
        "How many passengers were in each class?"
    ]

def send_message_to_backend(question: str) -> Dict[str, Any]:
    """Send a message to the backend and get the response."""
    try:
        payload = {
            "question": question,
            "session_id": st.session_state.session_id
        }
        
        response = requests.post(
            f"{BACKEND_URL}/chat",
            json=payload,
            timeout=30
        )
        
        if response.status_code == 200:
            return response.json()
        else:
            return {"error": f"Backend error: {response.status_code}"}
    
    except requests.exceptions.Timeout:
        return {"error": "Request timed out. Please try again."}
    except requests.exceptions.ConnectionError:
        return {"error": "Cannot connect to backend. Make sure the backend is running."}
    except Exception as e:
        return {"error": f"An error occurred: {str(e)}"}

def display_message(role: str, content: str, visualization: str = None):
    """Display a chat message with optional visualization."""
    with st.chat_message(role):
        if role == "assistant":
            st.markdown(content, unsafe_allow_html=True)
            if visualization:
                st.components.v1.html(visualization, height=400, scrolling=False)
        else:
            st.markdown(content)

def main():
    """Main Streamlit application."""
    initialize_session_state()
    
    # Header
    st.title("🚢 Titanic Dataset Chat Agent")
    st.markdown("Ask questions about the Titanic passengers and get insights with visualizations!")
    
    # Check backend connection
    if not check_backend_health():
        st.error("⚠️ Backend is not running! Please start the backend first:")
        st.code("python backend.py", language="python")
        st.stop()
    
    # Sidebar with information
    with st.sidebar:
        st.header("ℹ️ About")
        st.info("""
        This chatbot analyzes the Titanic dataset using natural language queries.
        
        **Features:**
        - Natural language questions
        - Text responses
        - Interactive visualizations
        - Real-time data analysis
        """)
        
        st.header("💡 Example Questions")
        examples = get_example_questions()
        for i, example in enumerate(examples):
            if st.button(example, key=f"example_{i}"):
                st.session_state.messages.append({"role": "user", "content": example})
                with st.spinner("Thinking..."):
                    response = send_message_to_backend(example)
                    if "error" in response:
                        st.session_state.messages.append({
                            "role": "assistant", 
                            "content": f"❌ {response['error']}"
                        })
                    else:
                        st.session_state.messages.append({
                            "role": "assistant",
                            "content": response.get("answer", ""),
                            "visualization": response.get("visualization")
                        })
                st.rerun()
        
        st.header("📊 Dataset Info")
        if st.button("Show Dataset Information"):
            try:
                response = requests.get(f"{BACKEND_URL}/dataset/info", timeout=5)
                if response.status_code == 200:
                    info = response.json()
                    st.json(info)
            except:
                st.error("Could not fetch dataset information.")
    
    # Chat interface
    st.header("💬 Chat with the Titanic Dataset")
    
    # Display chat messages
    for message in st.session_state.messages:
        display_message(
            message["role"], 
            message["content"],
            message.get("visualization")
        )
    
    # Chat input
    if prompt := st.chat_input("Ask a question about the Titanic dataset..."):
        # Add user message to chat
        st.session_state.messages.append({"role": "user", "content": prompt})
        display_message("user", prompt)
        
        # Get assistant response
        with st.spinner("Analyzing data..."):
            response = send_message_to_backend(prompt)
            
            if "error" in response:
                assistant_message = f"❌ {response['error']}"
                visualization = None
            else:
                assistant_message = response.get("answer", "I'm sorry, I couldn't process that question.")
                visualization = response.get("visualization")
            
            # Add assistant response to chat
            st.session_state.messages.append({
                "role": "assistant",
                "content": assistant_message,
                "visualization": visualization
            })
            
            display_message("assistant", assistant_message, visualization)
    
    # Clear chat button
    if st.button("Clear Chat", key="clear_chat"):
        st.session_state.messages = []
        st.rerun()
    
    # Footer
    st.markdown("---")
    st.markdown("Built with FastAPI, LangChain, and Streamlit 🚀")

if __name__ == "__main__":
    main()
