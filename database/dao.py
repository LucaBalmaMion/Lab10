from database.DB_connect import DBConnect
from model.bonifico import Bonifico
from model.banca import Banca
from model.filiale import Filiale

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def get_bonifici():
        cnx = DBConnect.get_connection()
        if cnx is not None:
            cursor = cnx.cursor(dictionary=True)
            query = ("""SELECT *
                        FROM bonifico """)
            result = []
            cursor.execute(query)
            for row in cursor:
                result.append(Bonifico(**row))
            return result
        else:
            raise ConnectionError

    @staticmethod
    def get_banche():
        cnx = DBConnect.get_connection()
        if cnx is not None:
            cursor = cnx.cursor(dictionary=True)
            query = ("""SELECT *
                        FROM banca """)
            result = []
            cursor.execute(query)
            for row in cursor:
                result.append(Banca(**row))
            return result
        else:
            raise ConnectionError

    @staticmethod
    def get_filiale():
        cnx = DBConnect.get_connection()
        if cnx is not None:
            cursor = cnx.cursor(dictionary=True)
            query = ("""SELECT *
                        FROM filiale """)
            result = []
            cursor.execute(query)
            for row in cursor:
                result.append(Filiale(**row))
            return result
        else:
            raise ConnectionError
