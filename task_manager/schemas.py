from pydantic import BaseModel,Field,field_validator
from typing import Literal
class TaskCreate(BaseModel):
    title: str = Field(min_length=3,max_length=50)
    priority: Literal["low","medium","high"]
    description: str =Field(default="No description")

    @field_validator("title")
    @classmethod
    def validate_title(cls, value):
        if not value[0].isupper():
            raise ValueError("Title must start with an uppercase letter")
        return value
    

from typing import Optional 

class TaskUpdate(BaseModel):
        title:Optional [str] = Field(default=None,min_length=3,max_length=50)
        priority: Optional [Literal["low","medium","high"]]=None
        description: Optional[str]=None

        @field_validator("title")
        @classmethod
        def validate_title(cls, value):
            if value is not None and not value[0].isupper():
                raise ValueError("Title must start with an uppercase letter")
            return value

class TaskResponse(BaseModel):
    task_id: int
    title: str
    priority: str
    description: str
    status: str 



task = TaskCreate(
    title="Study Python",
    priority="high",
    description="Prepare for exam"
)

print(task.model_dump())
print(task.model_dump_json())