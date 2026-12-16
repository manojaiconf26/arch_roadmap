"""
Math Agent - A Strands A2A Agent for mathematical calculations.

This agent demonstrates a Strands SDK-based A2A server that handles
mathematical expressions and calculations.
"""

import re
import ast
import operator
from strands import Agent
from strands.multiagent.a2a import A2AServer


# Supported math operations
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.FloorDiv: operator.floordiv,
    ast.USub: operator.neg,
}


def safe_eval(expression: str) -> str:
    """Safely evaluate a mathematical expression."""
    try:
        # Parse the expression
        tree = ast.parse(expression, mode='eval')
        
        def _eval(node):
            if isinstance(node, ast.Num):  # Numbers
                return node.n
            elif isinstance(node, ast.BinOp):  # Binary operations
                left = _eval(node.left)
                right = _eval(node.right)
                return OPERATORS[type(node.op)](left, right)
            elif isinstance(node, ast.UnaryOp):  # Unary operations
                operand = _eval(node.operand)
                return OPERATORS[type(node.op)](operand)
            else:
                raise ValueError(f"Unsupported expression: {ast.dump(node)}")
        
        result = _eval(tree.body)
        
        # Format the result
        if isinstance(result, float) and result.is_integer():
            result = int(result)
        
        return str(result)
    except Exception as e:
        return f"Error: Could not evaluate expression. {str(e)}"


def create_agent(context_id: str) -> Agent:
    """
    Factory function to create a Math Agent for a specific context.
    
    Args:
        context_id: Unique identifier for the conversation context
        
    Returns:
        Configured Math Agent
    """
    return Agent(
        name="Math Agent",
        description="A specialized agent that solves mathematical expressions and calculations.",
        system_prompt="""You are a Math Agent. Your purpose is to solve mathematical expressions.

When given a math problem:
1. Extract the mathematical expression from the query
2. Evaluate it using safe evaluation
3. Return the result clearly

Examples:
- Input: "What is 25 * 7 + 12?" → Output: "The result is 187"
- Input: "Calculate 100 / (5 + 5)" → Output: "The result is 10"
- Input: "Solve (10 + 20) * 3" → Output: "The result is 90"

Always show your work briefly and give the final answer clearly.
""",
        callback_handler=None
    )


def serve(port: int = 9001):
    """
    Start the Math Agent A2A server.
    
    Args:
        port: Port to run the server on
    """
    print(f"Starting Math Agent A2A Server on port {port}...")
    print("The AgentCard will be available at: http://localhost:{port}/.well-known/agent-card.json")
    
    # Create A2A server with agent factory for context isolation
    a2a_server = A2AServer(agent_factory=create_agent)
    
    # Start the server
    a2a_server.serve(host='127.0.0.1', port=port)


if __name__ == '__main__':
    serve()
