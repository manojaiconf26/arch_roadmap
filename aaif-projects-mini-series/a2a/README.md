# Teacher Agent Demo

A multi-agent system demonstrating **Teacher Agent** routing questions to **Math** and **English specialists**.

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                  Student Question                        │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│              Teacher Agent (port 9000)                  │
│  - Receives student questions                           │
│  - Detects subject (Math/English)                       │
│  - Routes to appropriate specialist                     │
└──────────────┬──────────────────────────────────────────┘
               │
               ├─ Math → Math Agent (Strands A2A, port 9001)
               │
               └─ English → English Agent (Traditional A2A, port 9002)
```

## Agents

### 1. Teacher Agent (Strands A2A)
- **Port**: 9000
- **Role**: Front-facing agent that routes questions
- **Implementation**: Uses `A2AAgent` to call specialists
- **Framework**: Strands SDK with A2A server

### 2. Math Agent (Strands A2A)
- **Port**: 9001
- **Role**: Handles mathematical calculations
- **Implementation**: Strands Agent with A2AServer
- **Example**: "What is 25 * 7 + 12?"

### 3. English Agent (Traditional A2A)
- **Port**: 9002
- **Role**: Handles English language questions
- **Implementation**: Traditional A2A server (AgentCard + executor)
- **Example**: "What is the past tense of run?"

## Installation

```bash
cd a2a
pip install -r requirements.txt
```

**Note:** Uses pinned versions for compatibility:
- `strands-agents==1.63.0`
- `a2a-sdk==0.3.26`

## Usage

### Start All Agents

**Terminal 1 - Teacher Agent:**
```bash
cd teacher_agent
python __main__.py
# Running on http://127.0.0.1:9000
```

**Terminal 2 - Math Agent:**
```bash
cd math_agent
python __main__.py
# Running on http://127.0.0.1:9001
```

**Terminal 3 - English Agent:**
```bash
cd english_agent
python __main__.py
# Running on http://127.0.0.1:9002
```

### Test the System

Ask the Teacher Agent (port 9000):

**Math Question:**
```
What is 25 * 7 + 12?
```
→ Teacher routes to Math Agent → Returns: "The result is 187"

**English Question:**
```
What is the past tense of run?
```
→ Teacher routes to English Agent → Returns: "The past tense of 'run' is 'ran'."

## Key Features

### Strands A2A Agent
```python
# Teacher Agent uses A2AAgent to call specialists
math_agent = A2AAgent(endpoint="http://127.0.0.1:9001")
result = math_agent("What is 25 * 7 + 12?")
```

### Traditional A2A Agent
```python
# English Agent exposes AgentCard + JSONRPC
uvicorn.run(app, host='127.0.0.1', port=9002)
```

### Interoperability
- Teacher Agent can call **either** specialist via `A2AAgent`
- Both specialists are A2A-compliant (different implementations)
- Shows **mixed-protocol** agent communication

## Files

```
strands-calculator-agent/
├── teacher_agent/
│   ├── agent.py          # Teacher Agent (Strands A2A)
│   └── __main__.py       # Server entry point
├── math_agent/
│   ├── agent.py          # Math Agent (Strands A2A)
│   └── __main__.py       # Server entry point
├── english_agent/
│   ├── agent_executor.py # English Agent (Traditional A2A)
│   └── __main__.py       # Server entry point
└── requirements.txt
```

## How It Works

1. **Student** asks question to Teacher Agent (port 9000)
2. **Teacher** detects subject from keywords
3. **Teacher** uses `A2AAgent` to call appropriate specialist
4. **Specialist** processes and returns answer
5. **Teacher** formats and returns to student

## Why This Demonstrates A2A

| Aspect | Example |
|--------|---------|
| **Agent Discovery** | Teacher uses `A2AAgent(endpoint=...)` |
| **Protocol** | Both specialists expose AgentCard |
| **Interoperability** | Strands A2AAgent calls both Strands and traditional A2A |
| **Routing** | Teacher routes to specialized agents |
