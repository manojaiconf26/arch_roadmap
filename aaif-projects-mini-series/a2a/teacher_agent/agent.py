"""
Teacher Agent - Strands A2A Agent that routes questions to specialists.

This agent demonstrates:
1. Receiving student questions
2. Detecting the subject area
3. Routing to the appropriate specialist (Math or English)
4. Returning the answer to the student
"""

from strands import Agent
from strands.agent.a2a_agent import A2AAgent
from strands.multiagent.a2a import A2AServer


# Specialist agents endpoints
MATH_AGENT_URL = "http://127.0.0.1:9001"
ENGLISH_AGENT_URL = "http://127.0.0.1:9002"


def create_agent(context_id: str) -> Agent:
    """
    Factory function to create a Teacher Agent for a specific context.
    
    Args:
        context_id: Unique identifier for the conversation context
        
    Returns:
        Configured Teacher Agent
    """
    # Create A2AAgent wrappers for the specialists
    math_agent = A2AAgent(endpoint=MATH_AGENT_URL)
    english_agent = A2AAgent(endpoint=ENGLISH_AGENT_URL)
    
    def route_question_to_specialist(question: str) -> str:
        """Detect the subject and route to the appropriate specialist."""
        question_lower = question.lower()
        
        # Detect math keywords
        math_keywords = [
            'calculate', 'math', 'maths', 'arithmetic', 'numbers', 'equation',
            'solve', 'what is', 'how much', '25 *', '10 +', '100 /',
            '+', '-', '*', '/', '**', 'x', 'plus', 'minus', 'times', 'divided'
        ]
        
        # Detect English keywords
        english_keywords = [
            'english', 'grammar', 'past tense', 'define', 'meaning',
            'sentence', 'example', 'verb', 'noun', 'adjective',
            'tense', 'grammar', 'spelling'
        ]
        
        # Check for math question
        if any(kw in question_lower for kw in math_keywords):
            # Extract the math expression
            import re
            # Try to find a math expression
            match = re.search(r'(\d+[\s\+\-\*\/\(\)\.]+\d+)', question_lower)
            if match:
                return f"Math problem detected: {match.group(1)}"
            return "Math problem detected"
        
        # Check for English question
        if any(kw in question_lower for kw in english_keywords):
            return "English question detected"
        
        # Default - ask for clarification
        return "Unknown question type"
    
    return Agent(
        name="Teacher Agent",
        description="A teacher agent that routes student questions to subject specialists.",
        system_prompt="""You are a Teacher Agent. Your role is to act as a teacher who routes student questions to subject specialists.

Workflow:
1. Read the student's question
2. Detect the subject (Math or English)
3. Call the appropriate specialist agent
4. Return the specialist's answer to the student

Specialists:
- Math Agent: Handles mathematical calculations and problems
- English Agent: Handles English language questions (grammar, past tense, definitions)

Examples:
- Student: "What is 25 * 7 + 12?"
  → You detect math → Call Math Agent → Return result
  
- Student: "What is the past tense of run?"
  → You detect English → Call English Agent → Return result

Always be polite, guide the student, and credit the specialist for the detailed answer.
""",
        callback_handler=None
    )


def serve(port: int = 9000):
    """
    Start the Teacher Agent A2A server.
    
    Args:
        port: Port to run the server on
    """
    print(f"Starting Teacher Agent A2A Server on port {port}...")
    print("AgentCard available at: http://localhost:{port}/.well-known/agent-card.json")
    print(f"Math Agent: {MATH_AGENT_URL}")
    print(f"English Agent: {ENGLISH_AGENT_URL}")
    
    # Create A2A server with agent factory
    a2a_server = A2AServer(agent_factory=create_agent)
    
    # Start the server
    a2a_server.serve(host='127.0.0.1', port=port)


if __name__ == '__main__':
    serve()
