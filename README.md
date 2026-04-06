\# Network Security Assistant (LangChain ReAct Agent)



\## Description

This project is a personal research assistant powered by LangChain and OpenAI, specifically designed with the persona of a Senior Network Security Consultant. The agent uses the ReAct (Reason + Act) pattern to solve user queries by deciding which tools to call and interpreting the results.



\## Tools Implemented

1\. \*\*Weather Tool\*\*: A mock tool that demonstrates the agent's ability to fetch environmental data for specific locations.

2\. \*\*Calculator\*\*: A math tool used to perform precise calculations, ensuring accuracy in technical responses.

3\. \*\*Current Time\*\*: A datetime tool that allows the agent to provide real-time situational awareness.



\## How to Run

1\. Clone this repository.

2\. Create a virtual environment: `python -m venv venv`

3\. Activate the environment: `venv\\Scripts\\activate`

4\. Install dependencies: `pip install -r requirements.txt`

5\. Create a `.env` file and add your `OPENAI\_API\_KEY=your\_key\_here`.

6\. Run the agent: `python agent.py`



\## Example Conversation

\*\*You\*\*: Who are you and what do you do?

\*\*Agent\*\*: I am a Senior Network Security Consultant. My role is to assist users in managing their network security infrastructure, ensuring that their systems are secure...



\*\*You\*\*: My name is Nihal. What time is it?

\*\*Agent\*\*: Hello Nihal! The current date and time is 2026-04-05 19:51:20.



\## Reflection

The most interesting part of this project was implementing the `MemorySaver` to allow the agent to maintain state and remember my name across different questions. The hardest part was navigating the recent deprecations in the LangGraph library, specifically moving from `state\_modifier` to the `prompt` parameter. If I had more time, I would integrate real-world security APIs like VirusTotal to allow the agent to analyze suspicious IP addresses or URLs in real-time.

