from unittest import mock

from mock_alchemy.mocking import UnifiedAlchemyMagicMock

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
