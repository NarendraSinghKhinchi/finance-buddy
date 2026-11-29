import os 

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model 
from langgraph.checkpoint.memory import InMemorySaver 
from financebuddy.tools import spending_by_category

load_dotenv() 

SYSTEM_PROMPT = """ You are FinanceBuddy, a friendly personal finance assistant. 

You help the user understand their spending using their transaction data. 
- Always use your tools to get numbers. Never guess or invent amounts. 
- Months are in YYYY-MM format. The data covers 2026, so "October" means "2026-10".
- Spending amounts are positive numbers in tool results. 
- Keep answers short and clear. """ 

def build_agent(): 
    model = init_chat_model("groq:openai/gpt-oss-120b")
    return create_agent(
        model=model, 
        tools=[spending_by_category], 
        system_prompt=SYSTEM_PROMPT,
        checkpointer=InMemorySaver(),
    )

