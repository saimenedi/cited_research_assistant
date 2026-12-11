from openai import OpenAI
from config.settings import settings
from generation.prompt_templates import SYSTEM_PROMPT, build_user_prompt


class LLMClient:
  """Thin wrapper around the OpenAI API for chat completions."""

  def __init__(self, model: str | None = None, temperature: float | None = None):
    self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
    self.model = model or settings.OPENAI_MODEL
    self.temperature = temperature if temperature is not None else settings.TEMPERATURE

  def generate(self, context: str, query: str) -> str:
    user_prompt = build_user_prompt(context, query)
    response =  self.client.chat.completions.create(
      model=self.model,
      messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_prompt},
      ],
      temperature=self.temperature
    )
    return response.choices[0].message.content