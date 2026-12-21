from unittest import mock

import pytest
from mock_alchemy.mocking import UnifiedAlchemyMagicMock
from sqlalchemy.exc import NoResultFound

from src.models.sqlite.entities.pets import PetsTable

from .pets_repository import PetsRepository


class MockConnection:
    def __init__(self) -> None:
        self.session = UnifiedAlchemyMagicMock(
            data=[
                (
                    # usando o mock de testing para chamar uma query,
                    [mock.call.query(PetsTable)],  # e dada uma query
                    [
                        PetsTable(name="dog", type="dog"),
                        PetsTable(name="cat", type="cat"),
                    ],  # recebo um resultado
                )
            ]
        )

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        pass


class MockConnectionNoResult:
    def __init__(self) -> None:
        self.session = UnifiedAlchemyMagicMock()
        # side_effect um efeito colateral dado uma ação.
        # ou seja quando enviarmos a nossa query o side_effect vai chamar nosso método de erro
        self.session.query.side_effect = self.__raise_no_result_found

    # obter todas as propriedades de side_effect -> *args, **kwargs
    def __raise_no_result_found(self, *args, **kwargs):
        raise NoResultFound("No result found")

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        pass


def test_list_pets():
    mock_connection = MockConnection()
    repo = PetsRepository(mock_connection)
    response = repo.list_pets()

    # verificação se a tabela foi chamada
    mock_connection.session.query.assert_called_once_with(PetsTable)
    # verificação se o método all foi chamado ou não
    mock_connection.session.all.assert_called_once()
    # verificação se o filter não foi chamado
    mock_connection.session.filter.assert_not_called()

    assert response[0].name == "dog"  # pyright: ignore[reportGeneralTypeIssues]


def test_delete_pet():
    mock_connection = MockConnection()
    repo = PetsRepository(mock_connection)

    repo.delete_pets("some-dog")

    mock_connection.session.query.assert_called_once_with(PetsTable)
    mock_connection.session.filter.assert_called_once_with(PetsTable.name == "some-dog")
    mock_connection.session.delete.assert_called_once()


def test_list_pets_no_result():
    mock_connection = MockConnectionNoResult()
    repo = PetsRepository(mock_connection)
    response = repo.list_pets()

    mock_connection.session.query.assert_called_once_with(PetsTable)
    # se caso não retornarmos todos os elementos
    mock_connection.session.all.assert_not_called()
    mock_connection.session.filter.assert_not_called()

    assert response == []  # então, uma lista vazia irá ser retornada


def test_delete_pet_error():
    mock_connection = MockConnectionNoResult()
    repo = PetsRepository(mock_connection)

    with pytest.raises(Exception):  # noqa: B017
        repo.delete_pets("some-dog")

    mock_connection.session.rollback.assert_called_once()
