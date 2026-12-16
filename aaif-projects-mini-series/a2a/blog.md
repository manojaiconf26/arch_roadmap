# Understanding Agent-to-Agent (A2A) Protocol

A2A (Agent-to-Agent) is an open standard protocol that enables AI agents to discover, communicate, and collaborate with each other. This guide covers the components, how Strands SDK integrates with A2A, and when to use it.

## Table of Contents
- [What is A2A?](#what-is-a2a)
- [Key Components](#key-components)
- [Strands SDK and A2A](#strands-sdk-and-a2a)
- [When to Use A2A](#when-to-use-a2a)
- [A2A vs Traditional A2A](#a2a-vs-traditional-a2a)

---

## What is A2A?

The [Agent-to-Agent (A2A) protocol](https://a2aproject.github.io/A2A/latest/) defines how AI agents can:
- **Discover** each other via AgentCards
- **Communicate** using standardized protocols (JSONRPC, GRPC, HTTP_JSON)
- **Collaborate** by delegating tasks to specialized agents

### Use Case: Teacher Agent with Specialists

Imagine a teacher agent that routes student questions to subject specialists:

```
Student → Teacher Agent → [Detects Math] → Math Agent (Strands A2A)
                                   ↓
                              [Detects English] → English Agent (Traditional A2A)
```

The Teacher Agent doesn't need to know math or English grammar - it delegates to specialists that expose their capabilities via A2A.

---

## Key Components

### 1. AgentCard

The **AgentCard** is a JSON document that exposes an agent's metadata:

```json
{
  "name": "Math Agent",
  "description": "A specialized agent for mathematical calculations",
  "version": "0.0.1",
  "supported_interfaces": [
    {
      "protocol_binding": "JSONRPC",
      "url": "http://127.0.0.1:9001",
      "protocol_version": "1.0"
    }
  ],
  "capabilities": {
    "streaming": true,
    "extended_agent_card": false
  }
}
```

**Where to find it:**
- Strands A2A: `http://localhost:9001/.well-known/agent-card.json`
- Traditional A2A: Configured endpoint in your routes

### 2. Protocol Bindings

A2A supports multiple protocol bindings:
- **JSONRPC** - Most common, uses HTTP POST with JSON messages
- **GRPC** - High-performance RPC framework
- **HTTP_JSON** - Simple HTTP with JSON payloads

### 3. JSONRPC Messages

The protocol uses JSON-RPC 2.0 for communication:

**Request:**
```json
{
  "jsonrpc": "2.0",
  "method": "SendMessage",
  "params": {
    "message": {
      "role": "ROLE_USER",
      "parts": [{"text": "What is 25 * 7 + 12?"}]
    }
  },
  "id": 1
}
```

**Response:**
```json
{
  "jsonrpc": "2.0",
  "result": {
    "taskState": "TASK_STATE_COMPLETED",
    "artifacts": [
      {
        "parts": [{"text": "The result is 187", "mediaType": "text/plain"}]
      }
    ]
  }
}
```

---

## Strands SDK and A2A

Strands SDK provides built-in A2A support through two components:

### A2AServer - Expose Your Agent

Create an A2A server that exposes your Strands agent:

```python
from strands import Agent
from strands.multiagent.a2a import A2AServer

def create_agent(context_id: str) -> Agent:
    return Agent(
        name="Math Agent",
        description="A math specialist",
        system_prompt="You solve math problems..."
    )

a2a_server = A2AServer(agent_factory=create_agent)
a2a_server.serve(host='127.0.0.1', port=9001)
```

**Key features:**
- Auto-generates AgentCard at `/.well-known/agent-card.json`
- Conversation isolation per `context_id`
- Streaming responses by default

### A2AAgent - Call Other Agents

Use `A2AAgent` to call other A2A-compliant agents:

```python
from strands.agent.a2a_agent import A2AAgent

# Call the math agent
math_agent = A2AAgent(endpoint="http://127.0.0.1:9001")

# Use it like a regular agent
result = math_agent("What is 25 * 7 + 12?")
print(result.message)
# {'role': 'assistant', 'content': [{'text': 'The result is 187'}]}
```

**Key features:**
- Works with any A2A server (Strands or traditional)
- Returns `AgentResult` same as local agents
- Handles protocol details automatically

---

## When to Use A2A

### ✅ Use A2A When:
- **Multi-agent systems** - Orchestrating multiple specialized agents
- **Cross-platform integration** - Calling agents built with other frameworks
- **Agent marketplace** - Discovering and consuming third-party agents
- **Microservices architecture** - Agent communication over HTTP
- **Routing/orchestration** - Teacher agents delegating to specialists

### ❌ Don't Use A2A When:
- **Single agent app** - Direct `Agent()` calls are simpler
- **Internal tools** - No need for protocol overhead
- **Simple scripts** - Function calls are more straightforward

### Comparison Table

| Scenario | Recommended Approach |
|----------|---------------------|
| Teacher agent + specialists | ✅ A2A |
| Single chatbot | ❌ Direct Agent() |
| Calling external API | ❌ Direct HTTP |
| Agent within same app | ❌ Direct calls |

---

## A2A vs Traditional A2A

### Strands A2A (Newer)

**Pros:**
- Auto-generates AgentCard
- Conversation isolation
- Streaming by default
- Simple `A2AAgent` interface
- Works with any A2A server

**Cons:**
- Requires Strands SDK
- Less control over protocol details

```python
# Strands A2A Server
a2a_server = A2AServer(agent_factory=create_agent)
a2a_server.serve()
```

### Traditional A2A (Manual)

**Pros:**
- Full control over AgentCard
- Custom routes and middleware
- Works with any A2A SDK

**Cons:**
- Manual AgentCard definition
- Manual task lifecycle management
- More boilerplate

```python
# Traditional A2A Server
agent_card = AgentCard(
    name="English Agent",
    supported_interfaces=[...],
    skills=[...]
)

request_handler = DefaultRequestHandler(
    agent_executor=EnglishAgentExecutor(),
    task_store=InMemoryTaskStore(),
    agent_card=agent_card
)
```

### Which Should You Use?

| Requirement | Use |
|-------------|-----|
| Simplicity | ✅ Strands A2A |
| Customization | ✅ Traditional A2A |
| Interoperability | ✅ Both work |
| Learning | ✅ Start with Strands |

---

## Real-World Example: Teacher Agent

Here's the complete flow from our Teacher Agent demo:

### 1. Math Agent (Strands A2A) - Port 9001

```python
from strands import Agent
from strands.multiagent.a2a import A2AServer

def create_agent(context_id: str) -> Agent:
    return Agent(
        name="Math Agent",
        system_prompt="Solve math expressions..."
    )

a2a_server = A2AServer(agent_factory=create_agent)
a2a_server.serve(port=9001)  # AgentCard at /.well-known/agent-card.json
```

### 2. English Agent (Traditional A2A) - Port 9002

```python
from a2a.server.routes import create_agent_card_routes, create_jsonrpc_routes

agent_card = AgentCard(
    name="English Agent",
    supported_interfaces=[...]
)

# AgentCard at / endpoint
```

### 3. Teacher Agent (Strands A2A) - Port 9000

```python
from strands import Agent
from strands.agent.a2a_agent import A2AAgent

math_agent = A2AAgent(endpoint="http://127.0.0.1:9001")
english_agent = A2AAgent(endpoint="http://127.0.0.1:9002")

def create_agent(context_id: str) -> Agent:
    return Agent(
        system_prompt="""
        1. Detect subject (Math/English)
        2. Route to appropriate specialist
        3. Return result to user
        """
    )
```

### Request Flow

```
Student: "What is 25 * 7 + 12?"
    ↓
Teacher Agent detects math
    ↓
Teacher calls math_agent() via A2AAgent
    ↓
Math Agent evaluates: 25 * 7 + 12 = 187
    ↓
Response returned through A2AAgent
    ↓
Teacher formats and returns to student
```

---

## Summary

| Concept | Description |
|---------|-------------|
| **AgentCard** | Agent metadata (name, interfaces, capabilities) |
| **A2AServer** | Expose your agent via A2A protocol |
| **A2AAgent** | Call other A2A agents |
| **JSONRPC** | Protocol for agent communication |
| **Context ID** | Isolates conversations per caller |

**Key Takeaway:** A2A is for **agent-to-agent communication**. If you're building a system where agents need to discover and call each other, A2A is the standard that makes it work.

---

## Further Reading

- [A2A Protocol Specification](https://a2aproject.github.io/A2A/latest/)
- [Strands A2A Documentation](https://strandsagents.com/docs/user-guide/sdk/multi-agent/agent-to-agent/)
- [Teacher Agent Demo](https://github.com/a2a-projects/a2a/tree/main/samples/python/agents/a2a)
