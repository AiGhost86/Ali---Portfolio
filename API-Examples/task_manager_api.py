from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import uuid

# تهيئة التطبيق
app = FastAPI(title="Task Manager API", description="A clean CRUD API example")

# نموذج البيانات (Pydantic Model) لضمان سلامة البيانات المدخلة
class Task(BaseModel):
    id: str
    title: str
    description: str | None = None
    is_completed: bool = False

# قاعدة بيانات وهمية (لأغراض العرض - في الواقع نستخدم PostgreSQL أو MongoDB)
tasks_db: List[Task] = []

@app.get("/tasks", response_model=List[Task], tags=["Tasks"])
async def get_all_tasks():
    """جلب جميع المهام المسجلة"""
    return tasks_db

@app.post("/tasks", response_model=Task, status_code=201, tags=["Tasks"])
async def create_task(task: Task):
    """إنشاء مهمة جديدة مع التحقق من عدم تكرار الـ ID"""
    # التحقق من عدم تكرار المهمة (Error Handling)
    if any(existing_task.id == task.id for existing_task in tasks_db):
        raise HTTPException(status_code=400, detail="Task with this ID already exists")
    
    tasks_db.append(task)
    return task

@app.put("/tasks/{task_id}", response_model=Task, tags=["Tasks"])
async def update_task_status(task_id: str, is_completed: bool):
    """تحديث حالة مهمة معينة (مكتملة أو غير مكتملة)"""
    for index, task in enumerate(tasks_db):
        if task.id == task_id:
            task.is_completed = is_completed
            tasks_db[index] = task
            return task
    
    raise HTTPException(status_code=404, detail="Task not found")

@app.delete("/tasks/{task_id}", status_code=204, tags=["Tasks"])
async def delete_task(task_id: str):
    """حذف مهمة بناءً على الـ ID"""
    for index, task in enumerate(tasks_db):
        if task.id == task_id:
            tasks_db.pop(index)
            return {"message": "Task deleted successfully"}
            
    raise HTTPException(status_code=404, detail="Task not found")
