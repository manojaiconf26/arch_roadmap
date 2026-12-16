"""English Agent A2A Server - Traditional A2A Implementation."""
import uvicorn

from a2a.server.request_handlers import DefaultRequestHandler
from a2a.server.routes import (
    create_agent_card_routes,
    create_jsonrpc_routes,
)
from a2a.server.tasks import InMemoryTaskStore
from a2a.types import (
    AgentCapabilities,
    AgentCard,
    AgentInterface,
    AgentSkill,
)
from agent_executor import EnglishAgentExecutor
from starlette.applications import Starlette


if __name__ == '__main__':
    # Define the English language skill
    skill = AgentSkill(
        id='english_tutor',
        name='English Tutor',
        description='A specialized agent for English language questions including past tense, definitions, and grammar.',
        input_modes=['text/plain'],
        output_modes=['text/plain'],
        tags=['a2a', 'english', 'tutor', 'grammar'],
        examples=[
            'What is the past tense of run?',
            'Define 'achievement'',
            'Example sentence with beautiful',
        ],
    )
    
    # Agent Card
    agent_card = AgentCard(
        name='English Agent',
        description='A specialized agent for English language questions.',
        version='0.0.1',
        default_input_modes=['text/plain'],
        default_output_modes=['text/plain'],
        capabilities=AgentCapabilities(streaming=True, extended_agent_card=False),
        supported_interfaces=[
            AgentInterface(
                protocol_binding='JSONRPC',
                url='http://127.0.0.1:9002',
                protocol_version='1.0',
            )
        ],
        skills=[skill],
    )
    
    # Request handler
    request_handler = DefaultRequestHandler(
        agent_executor=EnglishAgentExecutor(),
        task_store=InMemoryTaskStore(),
        agent_card=agent_card,
        extended_agent_card=None,
    )
    
    # Routes
    routes = []
    routes.extend(create_agent_card_routes(agent_card))
    routes.extend(create_jsonrpc_routes(request_handler, '/'))
    
    # App and server
    app = Starlette(routes=routes)
    uvicorn.run(app, host='127.0.0.1', port=9002)
