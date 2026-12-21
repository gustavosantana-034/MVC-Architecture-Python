import pytest

from src.models.sqlite.settings.connection import db_connection_handler

from .people_repository import PeopleRepository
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


@pytest.mark.skip(reason="Interaction with the database")
def test_insert_person():
    first_name = "name"
    last_name = "test"
    age = 22
    pet_id = 2

    repository = PeopleRepository(db_connection_handler)
    repository.insert_person(first_name, last_name, age, pet_id)


@pytest.mark.skip(reason="Interaction with the database")
def test_get_person():
    person_id = 4

    repository = PeopleRepository(db_connection_handler)
    response = repository.get_person(person_id)
    print()
    print(response)
    print(response.pet_name)
