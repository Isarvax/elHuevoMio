from fastapi import FastAPI, HTTPException
from typing import List

from app.store import Store
from app.schemas import NoteCreate, Note, NoteUpdate

app = FastAPI(title="Notes API", version="0.1")
store = Store()


@app.get("/")
def read_root():
    return {"status": "ok", "message": "Notes API"}


@app.post("/notes", response_model=Note, status_code=201)
def create_note(note: NoteCreate):
    return store.create(note)


@app.get("/notes", response_model=List[Note])
def list_notes():
    return store.list()


@app.get("/notes/{note_id}", response_model=Note)
def get_note(note_id: int):
    note = store.get(note_id)
    if note is None:
        raise HTTPException(status_code=404, detail="Note not found")
    return note


@app.put("/notes/{note_id}", response_model=Note)
def update_note(note_id: int, note: NoteUpdate):
    updated = store.update(note_id, note)
    if updated is None:
        raise HTTPException(status_code=404, detail="Note not found")
    return updated


@app.delete("/notes/{note_id}", status_code=204)
def delete_note(note_id: int):
    ok = store.delete(note_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Note not found")
    # 204 returns empty body
