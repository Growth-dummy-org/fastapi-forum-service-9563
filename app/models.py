from pydantic import BaseModel


class Forum(BaseModel):
    id: int
    name: str
    done: bool = False
    notes: str | None = None
