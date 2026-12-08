from database.DB_connect import DBConnect

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO

    @staticmethod
    def get_tratte_by_year(year):
        """
        Recupera tutte le tratte inaugurate entro l'anno indicato. Per ogni tratta restituisce: id e nome della prima e della seconda stazione

        param year: anno limite
        return: lista di tuple contenenti le informazioni sulle tratte

        """

        cnx = DBConnect.get_connection()

        # Se la connessione non è disponibile, restituiamo una lista vuota
        if cnx is None:
            return []

        cursor = cnx.cursor()

        try:

            # Recuperiamo le due stazioni collegate da ogni tratta.
            query = """
                SELECT s1.id, s1.nome, s2.id, s2.nome
                FROM tratta t, stazione s1, stazione s2
                WHERE t.id_stazione1 = s1.id
                AND t.id_stazione2 = s2.id
                AND t.anno <= %s
            """

            # Eseguiamo la query passando l'anno come parametro
            cursor.execute(query, (year,))

            result = cursor.fetchall()

            return result

        finally:

            cursor.close()
            cnx.close()


