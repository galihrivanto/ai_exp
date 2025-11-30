from crewai import Crew, Agent, Task, LLM
from dotenv import load_dotenv
import os
load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

llmgpt = LLM(
    model="openrouter/x-ai/grok-4.1-fast:free",
    api_key=OPENROUTER_API_KEY,
    stream=True
)

from crewai.events.event_types import LLMStreamChunkEvent
from crewai.events.base_event_listener import BaseEventListener

class MyCustomListener(BaseEventListener):
    timestamp_list = []
    def __init__(self):
        super().__init__()

    def setup_listeners(self, crewai_event_bus):
        @crewai_event_bus.on(LLMStreamChunkEvent)
        def on_llm_stream(source, event):
            print(event.chunk, end='')
            self.timestamp_list.append(event.timestamp)


def is_ordered(sequence: list[any]) -> bool:
    return all(sequence[i] <= sequence[i + 1] for i in range(len(sequence) - 1))

MyCustomListener()

llmgpt.call("Tell me a story under 50 words")

print("\nis ordered?", is_ordered(MyCustomListener.timestamp_list))
