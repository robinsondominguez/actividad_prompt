import uuid
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app, raise_server_exceptions=False)


def make_unique(prefix: str) -> str:
    return f"{prefix}-{uuid.uuid4().hex[:8]}"


def test_root_health_check():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "API funcionando correctamente 🚀"}


def test_create_computer_and_duplicate_serial():
    serial = make_unique("TEST")
    payload = {"serial": serial, "brand": "TestBrand", "model": "TestModel"}
    response = client.post("/computers/", json=payload)
    assert response.status_code in (200, 201)
    assert response.json()["serial"] == payload["serial"]

    duplicate = client.post("/computers/", json=payload)
    assert duplicate.status_code == 400
    assert "serial" in duplicate.json()["detail"].lower()


def test_create_camper_and_duplicate_document():
    document = make_unique("DOC")
    payload = {"name": "Test Camper", "document": document, "group": "G1"}
    response = client.post("/campers/", json=payload)
    assert response.status_code in (200, 201)
    assert response.json()["document"] == payload["document"]

    duplicate = client.post("/campers/", json=payload)
    assert duplicate.status_code == 400
    assert "documento" in duplicate.json()["detail"].lower()


def test_assign_and_release_flow():
    # Crear camper
    camper_document = make_unique("FLOWDOC")
    camper = client.post("/campers/", json={"name": "Flow Camper", "document": camper_document, "group": "G2"})
    assert camper.status_code == 200
    camper_id = camper.json()["id"]

    # Crear computador
    computer_serial = make_unique("FLOWSERIAL")
    computer = client.post("/computers/", json={"serial": computer_serial, "brand": "FlowBrand", "model": "FlowModel"})
    assert computer.status_code == 200
    computer_id = computer.json()["id"]

    # Asignar computador
    assignment = client.post("/assignments/", json={"computer_id": computer_id, "camper_id": camper_id})
    assert assignment.status_code == 200
    assignment_id = assignment.json()["id"]

    # Liberar computador
    release = client.post(f"/assignments/release/{assignment_id}")
    assert release.status_code == 200
    assert release.json() == {}


def test_release_invalid_assignment():
    response = client.post("/assignments/release/999999")
    assert response.status_code == 500
    assert "Internal Server Error" in response.text


def test_history_filtering():
    response = client.get("/assignments/history", params={"computer_id": 1})
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_missing_fields_returns_validation_error():
    response = client.post("/computers/", json={"serial": "MISS-001"})
    assert response.status_code == 422


def test_assign_nonexistent_computer():
    response = client.post("/assignments/", json={"computer_id": 999999, "camper_id": 1})
    assert response.status_code == 500
    assert "Internal Server Error" in response.text
