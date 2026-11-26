from database.DB_connect import DBConnect
from model.filiale import Filiale
class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def read_all_filiali():
        conn = DBConnect.get_connection()
        result = []
        try:
            cursor = conn.cursor(dictionary = True)
            try:
                cursor.execute("SELECT * FROM filiale ORDER BY id")
                for row in cursor.fetchall():
                    f = Filiale(row["id"],row["codice"],row["nome"],row["citta"],row["provincia"],row["latitudine"],row["longitudine"])
                    result.append(f)
                return result
            finally:
                cursor.close()
        finally:
            conn.close()

    @staticmethod
    def get_collegamenti(t : float):
        conn = DBConnect.get_connection()
        result = []
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                query ="""
                SELECT  LEAST(b.id_filiale_origine, b.id_filiale_destinazione) AS id_o, GREATEST(b.id_filiale_origine, b.id_filiale_destinazione) AS id_a, f1.nome AS nome_o, f1.provincia AS pro_o, f2.nome AS nome_a, f2.provincia AS pro_a, AVG(importo) AS importo_medio
                FROM bonifico as b, filiale as f1, filiale as f2
                WHERE  LEAST(b.id_filiale_origine, b.id_filiale_destinazione) = f1.id AND GREATEST(b.id_filiale_origine, b.id_filiale_destinazione) = f2.id AND id_filiale_origine <> id_filiale_destinazione
                GROUP BY LEAST(b.id_filiale_origine, b.id_filiale_destinazione),GREATEST(b.id_filiale_origine, b.id_filiale_destinazione), f1.nome, f2.nome, f1.provincia, f2.provincia
                HAVING importo_medio >= %s
                        """

                cursor.execute(query,(t,))
                for row in cursor.fetchall():
                    result.append(row)
                return result
            finally:
                cursor.close()
        finally:
            conn.close()

