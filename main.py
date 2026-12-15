from itertools import count
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Job Application Tracker")

Status = Literal["applied", "interview", "offer", "rejected"]


class ApplicationIn(BaseModel):
    """Data the user sends."""
    company: str = Field(min_length=1)
    role: str = Field(min_length=1)
    status: Status = "applied"


class Application(ApplicationIn):
    """Data the API returns."""
    id: int


applications: list[Application] = []
next_id = count(1)


def get_application(application_id: int) -> Application:
    for item in applications:
        if item.id == application_id:
            return item
    raise HTTPException(status_code=404, detail="Application not found")


@app.get("/applications", response_model=list[Application])
def list_applications(status: Status | None = None):
    if status is None:
        return applications
    return [item for item in applications if item.status == status]


@app.get("/applications/{application_id}", response_model=Application)
def read_application(application_id: int):
    return get_application(application_id)


@app.post("/applications", response_model=Application, status_code=201)
def create_application(data: ApplicationIn):
    new_item = Application(id=next(next_id), **data.model_dump())
    applications.append(new_item)
    return new_item


@app.put("/applications/{application_id}", response_model=Application)
def update_application(application_id: int, data: ApplicationIn):
    item = get_application(application_id)
    updated = Application(id=item.id, **data.model_dump())
    idx = applications.index(item)
    applications[idx] = updated
    return updated


@app.delete("/applications/{application_id}", status_code=204)
def delete_application(application_id: int):
    item = get_application(application_id)
    applications.remove(item)
    return None




