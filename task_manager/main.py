from fastapi import FastAPI,HTTPException
from models import Task
from schemas import TaskCreate,TaskUpdate,TaskResponse
from dataclasses import asdict

app = FastAPI()
tasks: dict[int,Task]= {}

def PydanticToDict(obj):
    data = obj.model_dump()
    return data

@app.post("/tasks")
def PostTask(req:TaskCreate):
    dic = PydanticToDict(req)
    task_id =len(tasks)+1

    dic["task_id"] = task_id
    dataclass_obj = Task(**dic)
    tasks[task_id]=dataclass_obj

    response_dic = asdict(dataclass_obj)
    response=TaskResponse(**response_dic)
    return response


@app.get("/tasks")
def GetTask():
    list_TaskResponse =[]
    for task in tasks.values():
        task_dict=asdict(task)
        response=TaskResponse(**task_dict)
        list_TaskResponse.append(response)
    return list_TaskResponse

@app.delete("/tasks/{task_id}")
def DeleteTask(task_id:int):
    if(task_id not in tasks):
        raise HTTPException(status_code=404,detail="Task not found")
    else:
        tasks.pop(task_id)
    return {"message": "Task deleted successfully"}


@app.patch("/tasks/{task_id}")
def UpdateTask(task_id: int, req: TaskUpdate):
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail="Task not found")


    update_data = req.model_dump(exclude_unset=True)
    existing_task = tasks[task_id]
    old_data = asdict(existing_task)
    new_data = {**old_data, **update_data} #Keeps the old values and overwrites only the updated fields.

    new_task = Task(**new_data)
    tasks[task_id] = new_task
    response_data = asdict(new_task)
    response = TaskResponse(**response_data)

    return response