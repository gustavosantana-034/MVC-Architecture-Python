from sqlalchemy import create_engine


class DBConnectionHandler:
    def __init__(self) -> None:
        # Nossa conexão será um arquivo
        self.__connection_string = "sqlite:///storage.db"
        # E nossa engine será None por hora
        self.__engine = None

    def connect_to_db(self):
        # Logo após nossa connection_string por ventura será nossa engine
        self.__engine = create_engine(self.__connection_string)

    def get_engine(self):
        # Somente retornando a engine para de fato averiguar se deu certo
        return self.__engine


db_connection_handler = DBConnectionHandler()  # Singleton Pattern
