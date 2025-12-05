#!/usr/bin/env python3
"""
Official LangChain Summarization Middleware
"""
import os
from pathlib import Path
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

def main():
    load_env()
    
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("Error: GOOGLE_API_KEY not found")
        return
    
    @tool
    def get_info(query: str) -> str:
        """Get information (dummy tool)"""
        return "This is a chat agent with summarization."
    
    main_model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=api_key)
    summary_model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=api_key)
    
    agent = create_agent(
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
    
    print("Official LangChain Summarization Middleware Ready")
    print("Triggers: tokens>=4000, keeps last 20 messages")
    
    config = {"configurable": {"thread_id": "1"}}
    
    while True:
        user_input = input("\n> ")
        if user_input.lower() in ['exit', 'quit']:
            break
        
        try:
            result = agent.invoke({"messages": [{"role": "user", "content": user_input}]}, config)
            print(f"\nAgent: {result['messages'][-1].content}")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()