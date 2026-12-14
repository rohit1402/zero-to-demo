import os
import tempfile

import pytest

os.environ["LLM_PROVIDER"] = "mock"
os.environ["DATABASE_PATH"] = os.path.join(tempfile.mkdtemp(), "test.db")


@pytest.fixture(scope="session")
def client():
    from fastapi.testclient import TestClient

    from app.main import app

    with TestClient(app) as c:
        yield c
