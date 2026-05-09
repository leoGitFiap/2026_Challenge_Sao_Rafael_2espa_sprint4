import oracledb
from entities.Prospectante import Prospectante
from entities.enums import AreaDeInteresse

class ProspectanteRepository:
    def __init__(self, connection):
        self.conn = connection

    def cadastrar(self, prospectante: Prospectante):
        cursor = self.conn.cursor()
        sql = """INSERT INTO prospectante (nome, email, telefone, area_de_interesse) 
                 VALUES (:1, :2, :3, :4) RETURNING id_prospectante INTO :5"""
        id_var = cursor.var(int)
        cursor.execute(sql, [prospectante.nome, prospectante.email, prospectante.telefone, prospectante.area_de_interesse.value, id_var])
        self.conn.commit()
        prospectante.id = id_var.getvalue()[0]
        cursor.close()

    def listar_todos(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT id_prospectante, nome, email, telefone, area_de_interesse FROM prospectante")
        lista = []
        for row in cursor:
            lista.append(Prospectante(id=row[0], nome=row[1], email=row[2], telefone=row[3], area_de_interesse=AreaDeInteresse(row[4])))
        cursor.close()
        return lista

    def buscar_por_id(self, id: int):
        cursor = self.conn.cursor()
        cursor.execute("SELECT id_prospectante, nome, email, telefone, area_de_interesse FROM prospectante WHERE id_prospectante = :1", [id])
        row = cursor.fetchone()
        cursor.close()
        if row:
            return Prospectante(id=row[0], nome=row[1], email=row[2], telefone=row[3], area_de_interesse=AreaDeInteresse(row[4]))
        return None

    def excluir(self, id: int):
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM prospectante WHERE id_prospectante = :1", [id])
        self.conn.commit()
        cursor.close()

    def atualizar_fase(self, id_prospectante: int, nova_fase: str):
        cursor = self.conn.cursor()
        cursor.execute("UPDATE prospectante SET fase = :1 WHERE id_prospectante = :2", [nova_fase, id_prospectante])
        self.conn.commit()
        cursor.close()