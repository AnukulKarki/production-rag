"""
API reqeuset and response models
pydantic models for input validation and response structure.
"""

from pydantic import BaseModel, Field
from datetime import datetime, timezone

class ChatRequest(BaseModel):
    """Incomming chat rtequests"""

    message: str = Field(
        ...,
        min_length = 1,
        max_length= 10000,
        description="This users message to the agent"
    )

    thread_id: str = Field(
        default="deafult",
        description="Conversation thread ID"
    )

class ChatRespoonse(BaseModel):
    """Chat response returned to the client."""
    response:str
    thread_id : str
    model_used : str
    cached: bool = False
    processign_time_ms : float
    timestamp: str = Field(default_factory=lambda: datetime.now(timezone.utc))

class HealthResponse(BaseModel):
    """Health check response"""
    status: str = "healthy"
    environment : str
    version: str ="1.0.0"
    cehcks:dict = {}


class MetricsResponse(BaseModel):
    total_requests: int
    total_errors: int
    error_rate: int
    avg_latency_ms: float
    cache_hit_rate: str
    total_input_tokens: int
    total_output_tokens: int

class ErrorResponse(BaseModel):
    error:str
    detail:str | None = None
    request_id:str | None = None