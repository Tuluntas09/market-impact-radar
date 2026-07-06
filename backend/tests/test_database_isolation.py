from app.db import database_path, initialize_database


def test_environment_database_override(isolated_database) -> None:
    assert database_path() == isolated_database
    initialize_database()
    assert isolated_database.exists()
