from aidial_client import Dial, AsyncDial

from task.clients.base import BaseClient
from task.constants import DIAL_ENDPOINT
from task.constants import API_KEY
from task.models.message import Message
from task.models.role import Role


class DialClient(BaseClient):

    _deployment_name: str = "gpt-4o"

    def __init__(self, deployment_name: str):
        super().__init__(deployment_name)        
        self.dial_client = Dial(api_key=API_KEY, base_url=DIAL_ENDPOINT)
        self.async_dial_client = AsyncDial(api_key=API_KEY, base_url=DIAL_ENDPOINT)

    def get_completion(self, messages: list[Message]) -> Message:
        response = self.dial_client.chat.completions.create(
            deployment_name=self._deployment_name,
            messages=[msg.to_dict() for msg in messages]
        )
        if not response.choices:
            raise Exception("No choices in response found")
        content = response.choices[0].message.content
        print(content)
        return Message(role=Role.AI, content=content)


    async def stream_completion(self, messages: list[Message]) -> Message:
        chunks = await self.async_dial_client.chat.completions.create(
            deployment_name=self._deployment_name,
            messages=[msg.to_dict() for msg in messages],
            stream=True
        )
        contents = []
        async for chunk in chunks:
            if chunk.choices and chunk.choices[0].delta.content:
                content_chunk = chunk.choices[0].delta.content
                print(content_chunk, end="", flush=True)
                contents.append(content_chunk)
        print()
        return Message(role=Role.AI, content="".join(contents))
