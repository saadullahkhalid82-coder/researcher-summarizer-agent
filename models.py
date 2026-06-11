from pydantic import BaseModel, Field


class RequestModel(BaseModel):
    topic: str = Field(
        ...,
        min_length=1,
        max_length=200,
        description="Topic to research and summarize"
    )

    user_id: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Unique user identifier"
    )


class ResponseModel(BaseModel):
    summary: str

    execution_time: float