import pytest
from src import database


@pytest.fixture(autouse=True)
def setup_test_database(tmp_path, monkeypatch):

    test_db = tmp_path / "test_brightline.db"

    monkeypatch.setattr(database, "DB_PATH", test_db)

    database.initialize_database()
    database.seed_crossings()

    yield 
