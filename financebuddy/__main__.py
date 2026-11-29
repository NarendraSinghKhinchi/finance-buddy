from financebuddy.agent import build_agent

def main():
    agent = build_agent()
    config = {"configurable": {"thread_id": "1"}}

    print("FinanceBuddy ready. Ask about your spending (type 'quit' to exit).") 

    while True: 
        question = input("\nYou: ").strip() 
        if question.lower() in ("quit", "exit"):
            break 
        if not question: 
            continue

        result = agent.invoke(
            {"messages": [{"role": "user", "content": question}]}, 
            config=config
        )
        print(f"\nFinanceBuddy: {result['messages'][-1].content}") 

if __name__ == "__main__":
    main()