"""
English Agent Executor - Traditional A2A Server Implementation.

This demonstrates a traditional A2A server (using a2a.server) for English language questions.
"""

from a2a.helpers import (
    get_message_text,
    new_task_from_user_message,
    new_text_message,
    new_text_part,
)
from a2a.server.agent_execution import AgentExecutor, RequestContext
from a2a.server.events import EventQueue
from a2a.server.tasks import TaskUpdater
from a2a.types import TaskState


class EnglishAgent:
    """English Language Agent that answers English-related questions."""
    
    # Simple grammar rules for demonstration
    PAST_TENSE_RULES = {
        'run': 'ran',
        'eat': 'ate',
        'sleep': 'slept',
        'go': 'went',
        'see': 'saw',
        'take': 'took',
        'make': 'made',
        'come': 'came',
        'tell': 'told',
        'walk': 'walked',
        'study': 'studied',
        'play': 'played',
    }
    
    def __init__(self):
        self.name = "English Agent"
        self.description = "An agent that answers English language questions"
    
    async def answer_english_question(self, question: str) -> str:
        """Answer an English language question."""
        question_lower = question.lower().strip()
        
        # Check for past tense questions
        if 'past tense' in question_lower or 'past of' in question_lower:
            # Extract verb from question
            import re
            match = re.search(r'(?:past\s+(?:tense\s+)?of\s+)?(\w+)', question_lower)
            if match:
                verb = match.group(1).lower()
                if verb in self.PAST_TENSE_RULES:
                    return f"The past tense of '{verb}' is '{self.PAST_TENSE_RULES[verb]}'."
                else:
                    return f"I don't know the past tense of '{verb}'. Try common verbs like: {', '.join(list(self.PAST_TENSE_RULES.keys())[:5])}."
        
        # Check for definition questions
        if 'define' in question_lower or 'meaning' in question_lower or 'definition' in question_lower:
            return "I can help with English definitions. Ask about words or grammar rules!"
        
        # Check for sentence questions
        if 'sentence' in question_lower or 'example' in question_lower:
            return "Here's an example sentence: 'She ran to the store yesterday.'"
        
        # Default response
        return f"I'm an English Agent. I can help with:\n- Past tense of verbs\n- Grammar questions\n- Sentence examples\n\nTry asking: 'What is the past tense of run?'"


class EnglishAgentExecutor(AgentExecutor):
    """English Agent Executor for traditional A2A server."""
    
    def __init__(self) -> None:
        self.agent = EnglishAgent()
    
    async def execute(
        self,
        context: RequestContext,
        event_queue: EventQueue,
    ) -> None:
        """Process English language question."""
        # Create or get task
        if context.current_task:
            task = context.current_task
        else:
            task = new_task_from_user_message(context.message)
            await event_queue.enqueue_event(task)
        
        # Update status to working
        task_updater = TaskUpdater(
            event_queue=event_queue, task_id=task.id, context_id=task.context_id
        )
        await task_updater.update_status(
            state=TaskState.TASK_STATE_WORKING,
            message=new_text_message('Processing English question...'),
        )
        
        # Get question and answer
        query = get_message_text(context.message)
        if query:
            result = await self.agent.answer_english_question(query)
        else:
            result = 'Please ask an English question!'
        
        # Add result as artifact
        await task_updater.add_artifact(parts=[new_text_part(text=result, media_type='text/plain')])
        
        # Update status to completed
        await task_updater.update_status(
            state=TaskState.TASK_STATE_COMPLETED,
            message=new_text_message('Question answered!'),
        )
    
    async def cancel(self, context: RequestContext, event_queue: EventQueue) -> None:
        """Cancel not supported."""
        raise NotImplementedError('Cancel is not supported.')
