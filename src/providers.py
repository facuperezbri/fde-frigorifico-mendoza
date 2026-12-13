from abc import ABC, abstractmethod
from anthropic import AsyncAnthropic


class LLMProvider(ABC):
    @abstractmethod
    async def generate(self, system_prompt: str, user_prompt: str) -> tuple[str, dict]:
        pass


class AnthropicProvider(LLMProvider):
    def __init__(self, api_key: str, model: str = 'claude-haiku-5-5'):
        self.model = model
        self.client = AsyncAnthropic(api_key=api_key)

    async def generate(self, system_prompt: str, user_prompt: str) -> tuple[str, dict]:
        response = await self.client.messages.create(
            model=self.model,
            max_tokens=1024,
            system=system_prompt,
            messages=[{"role": "user", "content": user_prompt}],
        )

        raw_text = next(
            block.text for block in response.content if block.type == "text"
        )
        usage = {
            "input_tokens": response.usage.input_tokens,
            "output_tokens": response.usage.output_tokens,
            "total_tokens": response.usage.input_tokens + response.usage.output_tokens,
        }

        return raw_text, usage
