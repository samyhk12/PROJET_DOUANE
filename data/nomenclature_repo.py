# Classe d'accès futur aux tables NC
class NomenclatureRepository:
    def __init__(self, conn):
        self.conn = conn

    def fetch_nc_codes(self, query: str):
        cur = self.conn.cursor()
        cur.execute(query)
        return cur.fetchall()
