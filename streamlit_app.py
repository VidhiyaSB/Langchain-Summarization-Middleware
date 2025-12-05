#!/usr/bin/env python3
"""
Streamlit UI for LangChain Summarization Middleware
"""
import os
from pathlib import Path
import streamlit as st
from langchain.agents import create_agent
from langchain.agents.middleware import SummarizationMiddleware
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool

def load_env():
    env_file = Path(".env")
    if env_file.exists():
        with open(env_file) as f:
            for line in f:
                if line.strip() and not line.startswith('#'):
                    key, value = line.strip().split('=', 1)
                    os.environ[key] = value

load_env()

st.title("🤖 LangChain Summarization Middleware")
st.caption("Auto-summarizes when tokens>4000 or messages>20")

@tool
def get_info(query: str) -> str:
    """Get information"""
    return "Chat agent with summarization."

if 'agent' not in st.session_state:
    api_key = os.getenv("GOOGLE_API_KEY")
    main_model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=api_key)
    summary_model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=api_key)
    
    st.session_state.agent = create_agent(
        model=main_model,
        tools=[get_info],
        middleware=[
            SummarizationMiddleware(
                model=summary_model,
                max_tokens_before_summary=4000,
                messages_to_keep=20,
            ),
        ],
    )
    st.session_state.config = {"configurable": {"thread_id": "1"}}
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

if prompt := st.chat_input("Type your message..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)
    
    with st.chat_message("assistant"):
        try:
            # Send full conversation history
            all_messages = [{"role": m["role"], "content": m["content"]} for m in st.session_state.messages]
            
            result = st.session_state.agent.invoke(
                {"messages": all_messages}, 
                st.session_state.config
            )
            response = result['messages'][-1].content
            
            if isinstance(response, list):
                response = response[0].get('text', str(response))
            
            st.write(response)
            st.session_state.messages.append({"role": "assistant", "content": response})
        except Exception as e:
            st.error(f"Error: {e}")