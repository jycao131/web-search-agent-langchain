from langchain.messages import AIMessage
from src.agent import CreateAgent

def main() -> None:
    agent = CreateAgent()
    
    print("Agent with Search tool")
    print("Type 'quit' to stop\n" )
    
    while True:
        question = input("Ask a question:").strip()
        
        if question.lower() in {"quit"}:
            print('Goodbye')
            break
        if not question:
            print("Please enter a question\n")
            continue
            
        result = agent.invoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": question
                    }
                ]
            }
        )
        final_answer = result['messages'][-1].content
        print("\n *** Answer ***")
        print(final_answer)
    
if __name__ == "__main__":
    main()
            


            