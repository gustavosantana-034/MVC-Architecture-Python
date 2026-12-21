from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


class DBConnectionHandler:
    def __init__(self) -> None:
        # Nossa conexão será um arquivo
        self.__connection_string = "sqlite:///storage.db"
        # E nossa engine será None por hora
        self.__engine = None
        self.session = None

    def connect_to_db(self):
        # Logo após nossa connection_string por ventura será nossa engine
        self.__engine = create_engine(self.__connection_string)

    def get_engine(self):
        # Somente retornando a engine para de fato averiguar se deu certo
        return self.__engine

    def __enter__(self):
        session_maker = sessionmaker()
        self.session = session_maker(bind=self.__engine)
        return self  # Retornando o contexto da classe

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.session.close()  # type: ignore


db_connection_handler = DBConnectionHandler()  # Singleton Pattern
