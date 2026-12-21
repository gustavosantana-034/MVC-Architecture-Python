import pytest

from src.models.sqlite.settings.connection import db_connection_handler

from .pets_repository import PetsRepository

# db_connection_handler.connect_to_db()


@pytest.mark.skip(reason="Interaction with the database")
def test_list_pets():
    repository = PetsRepository(db_connection_handler)
    response = repository.list_pets()
    print()
    print(response)


@pytest.mark.skip(reason="Interaction with the database")
def test_delete_pet():
    name = "belinha"

    repository = PetsRepository(db_connection_handler)
    repository.delete_pets(name)
