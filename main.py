from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from itertools import count
from typing import Literal
app = FastAPI(title="Job Application Tracker")


class ApplicationIn(BaseModel):
    """Data the user sends."""
    company: str = Field(min_length=1)
    role: str = Field(min_length=1)
    Status = Literal["applied", "interview", "offer", "rejected"]  # above class ApplicationIn

# inside ApplicationIn
Status = Literal["applied", "interview", "offer", "rejected"]


class ApplicationIn(BaseModel):
    """Data the user sends."""
    company: str = Field(min_length=1)
    role: str = Field(min_length=1)
    status: Status = "applied"


@app.get("/applications", response_model=list[Application])
def list_applications(status: Status | None = None):
    if status is None:
        return applications
    return [item for item in applications if item.status == status]  

@app.post("/applications", response_model=Application, status_code=201)
def create_application(data: ApplicationIn):
    new_item = Application(id=len(applications) + 1, **data.model_dump())
    applications.append(new_item)
    return new_item


@app.get("/applications", response_model=list[Application])
def list_applications(status: Status | None = None):
    if status is None:
        return applications
    return [item for item in applications if item.status == status]


@app.get("/applications/{application_id}", response_model=Application)
def get_application(application_id: int):
    for item in applications:
        if item.id == application_id:
            return item
    raise HTTPException(status_code=404, detail="Application not found")
    
@app.delete("/applications/{application_id}", status_code=204)
def delete_application(application_id: int):
    for item in applications:
        if item.id == application_id:
            applications.remove(item)
            return
    raise HTTPException(status_code=404, detail="Application not found")

@app.put("/applications/{application_id}", response_model=Application)
def update_application(application_id: int, data: ApplicationIn):
    item = get_application(application_id)
    updated = Application(id=item.id, **data.model_dump())
    applications[applications.index(item)] = updated
    return updated

