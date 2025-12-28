from fastapi import APIRouter, HTTPException, Response

from app.domain.schemas import TaskIn, TaskOut
from app.infra.store import store

router = APIRouter(prefix="/v1")


@router.post("/tasks", response_model=TaskOut, status_code=201)
def create_task(payload: TaskIn) -> TaskOut:
    return store.create(payload)


@router.get("/tasks/{task_id}", response_model=TaskOut)
def get_task(task_id: int) -> TaskOut:
    try:
        return store.get(task_id)
    except KeyError:
        raise HTTPException(status_code=404, detail="task not found")


@router.put("/tasks/{task_id}", response_model=TaskOut)
def update_task(task_id: int, payload: TaskIn) -> TaskOut:
    try:
        return store.update(task_id, payload)
    except KeyError:
        raise HTTPException(status_code=404, detail="task not found")


@router.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int) -> Response:
    try:
        store.delete(task_id)
    except KeyError:
        raise HTTPException(status_code=404, detail="task not found")
    return Response(status_code=204)
