"""
REFLECTION:
- Successes: Successfully implemented a ReAct agent with custom tools and memory. 
  The MemorySaver integration allows the agent to maintain context throughout the session.
- Challenges: Encountered issues with deprecated keyword arguments (state_modifier) due to 
  library updates, which required switching to the 'prompt' parameter. Finding the correct 
  starter code was also a hurdle.
- Future Improvements: I would like to integrate real-world cybersecurity APIs like 
  VirusTotal or Shodan to make the "Senior Network Security Consultant" persona 
  truly functional for technical tasks.
"""

import os
import datetime
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver

# 1. Load environment variables (API Key)
load_dotenv()

# 2. Tool Definitions (Requirement #1: 3 custom tools)

@tool
def get_weather(location: str) -> str:
    """Fetch the current weather for a specific location."""
    # Placeholder for basic weather tool
    return f"The weather in {location} is currently sunny and 22°C."

@tool
def calculate(expression: str) -> str:
    """Evaluate simple math expressions safely."""
    try:
        # Note: Using eval for simplicity in this assignment
        return str(eval(expression))
    except Exception as e:
        return f"Error calculating: {e}"

@tool
def get_current_time() -> str:
    """Return the current date and time."""
    # Added as the 3rd required tool
    return f"The current date and time is {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}."

# List of tools the agent is allowed to use
tools = [get_weather, calculate, get_current_time]

# 3. Setup the AI Model and Memory
llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
memory = MemorySaver() # Bonus: Enables the agent to remember the conversation

# 4. Agent Creation (Requirement #3: Customized Personality)
system_prompt = (
    "You are a Senior Network Security Consultant. "
    "You are professional, precise, and help users manage their daily tasks "
    "while maintaining a focus on efficiency and security."
)

# We add 'checkpointer=memory' to give the agent a "brain" for the session
agent = create_react_agent(llm, tools, prompt=system_prompt, checkpointer=memory)

# 5. Conversation Loop (Requirement #4 & #5: Improved Error Handling)
def main():
    print("--- Network Security Assistant Active ---")
    print("Type 'exit' to quit.")
    
    # Configuration for memory (Thread ID keeps the conversation linked)
    config = {"configurable": {"thread_id": "1"}}
    
    while True:
        try:
            user_input = input("\nYou: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() in ['exit', 'quit']:
                print("Logging out. Goodbye!")
                break
                
            # Send the user message to the agent with memory config
            result = agent.invoke({"messages": [("user", user_input)]}, config=config)
            
            # Print the final response from the AI
            print(f"\nAgent: {result['messages'][-1].content}")
            
        except KeyboardInterrupt:
            # Handle Ctrl+C (Requirement #5)
            print("\n\nSession interrupted. Please type 'exit' to close the program.")
        except Exception as e:
            # Specific Error Handling (Requirement #5)
            error_msg = str(e).lower()
            if "api_key" in error_msg:
                print("\n[!] System Error: Authentication failed. Check your .env file.")
            elif "rate_limit" in error_msg:
                print("\n[!] System Error: OpenAI rate limit reached. Wait 60 seconds.")
            else:
                print(f"\n[!] Unexpected System Error: {e}")

if __name__ == "__main__":
    main()