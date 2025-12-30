from langchain.chat_models import init_chat_model
from deepagents import create_deep_agent

model = init_chat_model("openai:gpt-5-nano-2025-08-07")
agent = create_deep_agent(
    model=model,
)