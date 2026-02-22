import asyncio

from task.clients.client import DialClient
from task.constants import DEFAULT_SYSTEM_PROMPT
from task.models.conversation import Conversation
from task.models.message import Message
from task.models.role import Role


async def start(stream: bool) -> None:
    # 1.1. Create DialClient
    client = DialClient(deployment_name="gpt-4o")

    # 2. Create Conversation object
    conversation = Conversation()

    # 3. Get system prompt from console or use default
    system_prompt = input(f"Enter system prompt (or press Enter to use default): ").strip()
    if not system_prompt:
        system_prompt = DEFAULT_SYSTEM_PROMPT
    conversation.add_message(Message(role=Role.SYSTEM, content=system_prompt))

    # 4. Infinite loop to get user input
    while True:
        user_input = input("You: ").strip()

        # 5. Exit condition
        if user_input.lower() == "exit":
            break

        # 6. Add user message to conversation history
        conversation.add_message(Message(role=Role.USER, content=user_input))

        # 7. Call completion (streaming or regular)
        if stream:
            response_message = await client.stream_completion(conversation.get_messages())
        else:
            response_message = client.get_completion(conversation.get_messages())

        # 8. Add generated message to history
        conversation.add_message(response_message)


asyncio.run(
    start(True)
)
