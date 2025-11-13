from dotenv import load_dotenv
load_dotenv()
import streamlit as st
from PIL import Image
from google import genai
from google.genai.errors import APIError 
import os
from groq import Groq

# Get API Keys
Gemini_api_key = os.getenv("GEMINI_API_KEY")
Groq_api_key = os.getenv("GROQ_API_KEY")

def receipts_agent():
    st.set_page_config(page_title="Receipt Agent", page_icon="🧾", layout="centered")

    # 💅 CSS (omitted for brevity)
    st.markdown("""
        <style>
            .stApp { background: linear-gradient(135deg, #f0f2f5, #dfe9f3); font-family: 'Poppins', sans-serif; }
            .title { text-align: center; color: #2c3e50; font-size: 2.2rem; font-weight: 700; margin-bottom: 5px; }
            .subtitle { text-align: center; color: #555; font-size: 1rem; margin-bottom: 25px; }
            .upload-box { background-color: #ffffff; border: 2px dashed #6c63ff; border-radius: 15px; padding: 25px; text-align: center; margin-bottom: 20px; box-shadow: 0 4px 10px rgba(0,0,0,0.05); }
            .stFileUploader label p { color: #333333 !important; font-weight: 600 !important; opacity: 1 !important; }
            .stChatMessage { color: #333333; }
            .stChatMessage > div[data-testid="stChatMessageContent"] { color: #333333 !important; }
        </style>
    """, unsafe_allow_html=True)

    # 🧾 Header
    st.markdown("<div class='title'>🧾 Receipt Agent</div>", unsafe_allow_html=True)
    st.markdown("<div class='subtitle'>Upload your receipt and chat with the AI</div>", unsafe_allow_html=True)

    # Initiating Chat History and Image State
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
        st.session_state.current_image = None
        st.session_state.last_uploaded_name = None
        st.session_state.gemini_chat = None

    # 📤 Upload Section
    st.markdown("<div class='upload-box'>", unsafe_allow_html=True)
    uploaded_image = st.file_uploader("Upload Receipt Image", type=["jpg", "jpeg", "png"])
    st.markdown("</div>", unsafe_allow_html=True)
    
    if uploaded_image:
        if uploaded_image.name != st.session_state.last_uploaded_name:
            st.session_state.current_image = Image.open(uploaded_image)
            st.session_state.last_uploaded_name = uploaded_image.name
            st.session_state.chat_history = []
            st.session_state.gemini_chat = None
            st.rerun()

        st.image(st.session_state.current_image, caption="Uploaded Image", width='stretch')

    # Display Chat History
    for role, text in st.session_state.chat_history:
        with st.chat_message(role):
            st.markdown(text)

    # Getting input by user
    if input_text:=st.chat_input("Ask Anything about the image:", disabled=st.session_state.current_image is None):
        st.session_state.chat_history.append(("user",input_text))
        with st.chat_message("user"):
            st.markdown(input_text)

        agent = ""

        with st.spinner("Analyzing your receipt... Please wait ⏳"):
            
            # --- Attempt 1: Gemini (Multimodal Chat) ---
            if Gemini_api_key:
                try:
                    # FIX: Ensure client is created *fresh* inside the try block for robustness
                    client = genai.Client(api_key=Gemini_api_key) 

                    if st.session_state.gemini_chat is None:
                        # Create the chat session using the new client
                        st.session_state.gemini_chat = client.chats.create(model="gemini-2.5-flash")
                    
                    contents = []
                    is_first_turn = st.session_state.gemini_chat.get_history() == [] and st.session_state.current_image
                    
                    if is_first_turn:
                        contents.append(st.session_state.current_image)
                        contents.append(input_text)
                    else:
                        contents.append(input_text)

                    # Send message using the chat session
                    response = st.session_state.gemini_chat.send_message(contents)
                    agent = response.text
                    
                except APIError as e:
                    st.warning(f"Gemini API failed: {e}. Falling back to Groq (Text-only)...")
                except Exception as e:
                     st.warning(f"Gemini failed: {e}. Falling back to Groq (Text-only)...")

            # --- Attempt 2: Groq (Text-only Fallback) ---
            if not agent and Groq_api_key:
                try:
                    groq_client = Groq(api_key=Groq_api_key)
                    
                    messages = []
                    
                    # Compile all history to maintain context
                    for role, text in st.session_state.chat_history:
                        if role == "user":
                            # Only inject image context into the first user prompt
                            if len(messages) == 0 and st.session_state.current_image:
                                text = f"Based on the uploaded receipt, answer: {text}"
                            messages.append({"role": "user", "content": text})
                        elif role == "agent":
                            messages.append({"role": "assistant", "content": text})

                    chat_completion = groq_client.chat.completions.create(
                        messages=messages,
                        model="llama-3.1-8b-instant",
                    )
                    
                    agent = chat_completion.choices[0].message.content

                except Exception as e:
                    agent = f"Both Gemini and Groq failed. Groq Error: {e}"
            
            elif not agent:
                 agent = "Error: Neither GEMINI_API_KEY nor GROQ_API_KEY is set or the service is unreachable."


        # Display final agent response
        st.session_state.chat_history.append(("agent",agent))
        with st.chat_message("agent"):
            st.markdown(agent)
            
#Run app
if __name__=="__main__":
    receipts_agent()