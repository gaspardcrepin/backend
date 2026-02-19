from pydantic import BaseModel, Field

class InferenceBase(BaseModel):
    """The base class of our pydantic models."""
    pass

class PromptIn(InferenceBase):
    """
    Docstring for PromptIn
    """

    role: str
    content: str

    model_config = {
        "json_schema_extra": {
            "examples": [{"role": "user", "content" : "this is a test"}],
        },
    }

class PromptOut(InferenceBase):
    """
    Docstring for PromptOut
    """

    answer:str

class Chat(BaseModel):
    """
    Docstring for Chat
    """

    model:str
    temperature: float | None = Field(ge=0.0, le=1.0, default=0.7)
    messages: list[dict[str, str]]