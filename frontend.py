import streamlit as st 
from ai_researcher_2 import INITIAL_PROMPT, graph, config

from pathlib import Path
import logging
from langchain_core.messages import AIMessage

#setting up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

#app config
st.set_page_config(page_title="RESEARCH AI AGENT")
st.title("Research AI Agent")

#initialize session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
    logger.info("initialized chat history")
    
if "pdf_path" not in st.session_state:
    st.session_state.pdf_path = None
    logger.info("initialized pdf path")
    
user_input = st.chat_input("what research do you want to do today?")

if user_input:
    logger.info(f"User input: {user_input}")
    st.session_state.chat_history.append({"role":"user", "content":user_input})
    st.chat_message("user").write(user_input)
    
    
    chat_input = {"messages" : [{"role" : "system", "content" : INITIAL_PROMPT}] + st.session_state.chat_history}
    
    logger.info("Starting agent processing...")
    
    
    full_response = ""
    for s in graph.stream(chat_input, config, stream_mode = "values"):
        message = s["messages"][-1]
        
        if getattr(message, "tool_calls", None):
            for tool_call in message.tool_calls:
                logger.info(f"Tool call: {tool_call['name']}")
             
        if isinstance(message, AIMessage) and message.content:
            text_content = message.content if isinstance(message.content, str) else str(message.content)
            
            full_response += text_content + " "
            st.chat_message("assistant").write(full_response)
            
    if full_response:
        st.session_state.chat_history.append({"role":"assistant", "content":full_response})
        
if st.session_state.pdf_path and st.session_state.pdf_path.exists():
    with open(st.session_state.pdf_path, "rb") as f:
        st.download_button(
            "Download Research Paper",
            f ,
            file_name = st.session_state.pdf_path.name,
            mime="application/pdf"
        )
    logger.info("PDF download button displayed")


