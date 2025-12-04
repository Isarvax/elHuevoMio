from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    r = client.get("/")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"


def test_crud_notes():
    # Crear
    r = client.post("/notes", json={"title": "primera", "content": "contenido"})
    assert r.status_code == 201
    note = r.json()
    assert note["id"] == 1
    assert note["title"] == "primera"

    # Listar
    r = client.get("/notes")
    assert r.status_code == 200
    notes = r.json()
    assert isinstance(notes, list)
    assert len(notes) >= 1

    # Obtener
    r = client.get("/notes/1")
    assert r.status_code == 200
    assert r.json()["title"] == "primera"

    # Actualizar
    r = client.put("/notes/1", json={"title": "actualizada"})
    assert r.status_code == 200
    assert r.json()["title"] == "actualizada"

    # Eliminar
    r = client.delete("/notes/1")
    assert r.status_code == 204

    # Confirmar eliminación
    r = client.get("/notes/1")
    assert r.status_code == 404