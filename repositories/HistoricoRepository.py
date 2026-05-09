import oracledb
from entities.Historico import HistoricoAcao
from datetime import datetime

class HistoricoRepository:
    def __init__(self, connection):
        self.conn = connection

    def registrar_acao(self, entidade: str, registro_id: int, descricao: str):
        cursor = self.conn.cursor()
        sql = """INSERT INTO historico_acao (entidade_afetada, registro_id, descricao, data_hora) 
                 VALUES (:1, :2, :3, CURRENT_TIMESTAMP)"""
        cursor.execute(sql, [entidade, registro_id, descricao])
        self.conn.commit()
        cursor.close()

    def listar_ultimas_acoes(self, limite: int = 50):
        cursor = self.conn.cursor()
        sql = "SELECT id, entidade_afetada, registro_id, descricao, data_hora FROM historico_acao ORDER BY data_hora DESC FETCH FIRST :1 ROWS ONLY"
        cursor.execute(sql, [limite])
        lista = []
        for row in cursor:
            lista.append(HistoricoAcao(id=row[0], entidade_afetada=row[1], registro_id=row[2], descricao=row[3], data_hora=row[4]))
        cursor.close()
        return lista