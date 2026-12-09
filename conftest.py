import utils
import pytest
from database import create_tables


@pytest.fixture
def empty_db(tmp_path, monkeypatch):
    # base vide dans un dossier temporaire, jetée après le test
    monkeypatch.setattr(utils, 'DB_PATH', tmp_path / 'test.db')
    create_tables()

