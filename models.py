from pydantic import BaseModel, Field, field_validator


class ChatRequest(BaseModel):
    prompt: str = Field(min_length=1)

    @field_validator("prompt")
    @classmethod
    def clean_prompt(cls, prompt: str) -> str:
        # Remove front and last spaces and empty space text reject
        prompt = prompt.strip()

        if not prompt:
            raise ValueError("Prompt must not be blank")

        return prompt


class ChatResponse(BaseModel):
    llm: str
    response: str
