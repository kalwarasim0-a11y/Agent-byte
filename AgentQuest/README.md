
# AGENT BYTE - AI DETECTIVE AGENT

## 1. Project Overview

Agent Byte is an AI-powered detective agent developed using Python and Groq.

Its mission is to investigate the missing samosa tray by searching evidence, checking suspect alibis, calculating travel times, decoding secret messages and maintaining short-term and long-term memory.

The agent uses an LLM to select Python tools and make evidence-based decisions.

## 2. Technologies Used

- Programming Language: Python 3.15
- IDE: Visual Studio Code
- AI Provider: Groq
- AI Model: openai/gpt-oss-20b
- Short-Term Memory: Python conversation buffer
- Long-Term Memory: JSON notebook
- API Integration: Groq Python SDK
- Environment Variables: python-dotenv

## 3. Project Features

### Investigation Tools

1. search_clue()
2. decode_message()
3. check_alibi()
4. travel_time()

### Memory Tools

1. save_note()
2. recall_notes()
3. retract_note()

### Additional Tools

1. list_suspects()
2. add_minutes()
3. reveal_late_clue()

## 4. Project Structure

AgentQuest/
- main.py
- agent.py
- tools.py
- memory.py
- case_loader.py (if included)
- case_file.json
- case_notebook.json
- test_tools.py
- test_memory.py
- test_notebook.py
- test_agent_memory.py
- test_retraction.py
- prepare_restart.py
- final_investigation.py
- test_groq.py
- evidence/
- .env
- .gitignore
- requirements.txt

## 5. Installation

Python 3.10 or newer is required.

Install dependencies:

    pip install -r requirements.txt

Create a .env file in the main project folder:

    GROQ_API_KEY=your_groq_api_key_here

Never share or submit the actual API key.

## 6. How to Run

Activate the virtual environment:

    .venv\Scripts\Activate.ps1

Start Agent Byte:

    python main.py

Type your investigation questions in the terminal.

Type exit to close the application.

## 7. Memory Design

### Short-Term Memory

Short-term memory stores recent messages in RAM.

It allows Agent Byte to understand follow-up questions and remember previous conversation context.

The implementation uses a configurable message buffer.

### Long-Term Memory

Long-term memory is stored in case_notebook.json.

Each note includes:
- ID
- Kind
- Text
- Source
- Confidence
- Status
- Retraction reason
- Timestamp

The agent can save, recall and retract notes.

Retracted notes are preserved to maintain an audit trail.

## 8. Evidence Trust Policy

The agent follows this evidence hierarchy:

1. High-reliability sensor records and physical evidence receive the highest priority.
2. Medium-reliability forensic evidence supports investigation hypotheses.
3. Eyewitness testimony must be compared against independent records.
4. Anonymous tips have the lowest priority until independently verified.

The agent does not automatically accept an anonymous tip.

## 9. Testing

The project includes tests for:

- Four investigation tools
- Groq API connection
- Before-and-after short-term memory
- Permanent notebook saving and retrieval
- Evidence retraction
- Notebook restart persistence
- Final investigation
- Anonymous tip evaluation

Execution logs are stored in the evidence folder.

## 10. AI Assistance Disclosure

ChatGPT was used as an AI coding assistant for project planning, Python code guidance, debugging and understanding tool integration.

Groq was used as the LLM provider for Agent Byte.

All generated code was tested during development. The project developer should be able to explain the implemented functions and architecture.

## 11. What I Learned

1. I learned how an AI agent uses tools to interact with external data instead of relying only on its language model.

2. I learned the difference between short-term conversation memory and persistent long-term memory.

3. I learned how an agent can evaluate new evidence, update previous conclusions and preserve an audit trail through memory retraction.
