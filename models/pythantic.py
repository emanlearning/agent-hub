from pydantic import BaseModel

# pydantic schema
class Task(BaseModel):
    task: str
