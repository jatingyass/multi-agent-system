"""Input validation schemas."""
from pydantic import BaseModel, validator

class TaskInput(BaseModel):
    task: str
    @validator('task')
    def validate_task(cls, v):
        return v.strip()
