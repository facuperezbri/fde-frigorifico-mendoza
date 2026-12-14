import asyncio
import os
import sys
import time
from pathlib import Path

from anthropic import APIConnectionError, APIError, RateLimitError
from dotenv import load_dotenv
from pydantic import ValidationError

from src.prompts import SYSTEM_PROMPT, USER_PROMPT_TEMPLATE
from src.providers import AnthropicProvider, LLMProvider
from src.schemas import OrderInput, OrderOutput

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


load_dotenv()


INPUT_PRICE_PER_1M = 0.10
OUTPUT_PRICE_PER_1M = 0.50

provider = AnthropicProvider(
    api_key=os.getenv("ANTHROPIC_API_KEY"),
)


async def run_engine(order_input: OrderInput, provider: LLMProvider):
    user_prompt = USER_PROMPT_TEMPLATE.format(**order_input.model_dump())

    start_time = time.perf_counter()

    for attempt in range(2):
        try:
            raw_text, usage = await provider.generate(SYSTEM_PROMPT, user_prompt=user_prompt)

            try:
                output = OrderOutput.model_validate_json(raw_text)
                latency_ms = (time.perf_counter() - start_time) * 1000
                cost_usd = (
                    (usage["input_tokens"] / 1_000_000) * INPUT_PRICE_PER_1M
                    + (usage["output_tokens"] / 1_000_000) *
                    OUTPUT_PRICE_PER_1M
                )

                return {
                    "status": "success",
                    "output": output.model_dump(mode="json"),
                    "tokens": usage,
                    "cost_usd": round(cost_usd, 6),
                    "latency_ms": round(latency_ms, 1),
                }

            except ValidationError as val_err:
                failed_fields = [err["loc"] for err in val_err.errors()]
                print(
                    f"[Attempt {attempt + 1}] Validation failed on fields: {failed_fields}")

                if attempt == 1:
                    latency_ms = (time.perf_counter() - start_time) * 1000
                    return {
                        "status": "validation_error",
                        "failed_fields": failed_fields,
                        "raw_response": raw_text,
                        "latency_ms": round(latency_ms, 1),
                    }

        except (RateLimitError, APIConnectionError, APIError) as api_err:
            latency_ms = (time.perf_counter() - start_time) * 1000
            return {
                "status": "api_error",
                "error": str(api_err),
                "latency_ms": round(latency_ms, 1),
            }


samples = [
    OrderInput(
        client_code="CLI-0042",
        raw_message="""
        Hola, mandame 15 kg de paleta fetitas y 2 cajas de salame milán para el viernes.
        """
    ),
    OrderInput(
        client_code="CLI-0017",
        raw_message="""
        Buen día, para el almacén de Godoy Cruz necesito 3 hormas de tybo, 5 kg de bondiola y 1 caja de chorizo colorado.
        """
    ),
    OrderInput(
        client_code="CLI-0129",
        raw_message="""
        Che, ¿a cuánto tenés el kilo de jamón cocido natural por mayor esta semana?
        """
    ),
    OrderInput(
        client_code="CLI-0928",
        raw_message="""
        Mandame lo mismo que me trajiste el martes pasado pero un poco más de fiambre.
        """
    ),
    OrderInput(
        client_code="CLI-0042",
        raw_message="""
        ¿A qué hora juega Boca hoy y por qué canal lo pasan?
        """
    ),
]


if __name__ == "__main__":
    for sample in samples:
        result = asyncio.run(run_engine(
            provider=provider, order_input=sample))
        print(result)
