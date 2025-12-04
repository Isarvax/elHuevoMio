from typing import Dict, List, Optional
from app.schemas import NoteCreate, NoteUpdate


class Store:
    """
    Simple in-memory store for notes.
    This is intentionally simple so it's easy to swap for DB later.
    """

    def __init__(self):
        self._data: Dict[int, Dict] = {}
        self._next_id = 1

    def create(self, note: NoteCreate) -> Dict:
        obj = {"id": self._next_id, "title": note.title, "content": note.content}
        self._data[self._next_id] = obj
        self._next_id += 1
        return obj

    def list(self) -> List[Dict]:
        return list(self._data.values())

    def get(self, note_id: int) -> Optional[Dict]:
        return self._data.get(note_id)

    def update(self, note_id: int, note: NoteUpdate) -> Optional[Dict]:
        existing = self._data.get(note_id)
        if not existing:
            return None
        if note.title is not None:
            existing["title"] = note.title
        if note.content is not None:
            existing["content"] = note.content
        return existing

    def delete(self, note_id: int) -> bool:
        return self._data.pop(note_id, None) is not None