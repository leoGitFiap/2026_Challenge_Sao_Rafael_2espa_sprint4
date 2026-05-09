import oracledb
from entities.Vendedor import Vendedor
from entities.Endereco import Endereco
from entities.enums import Qualificacao

class ProfissionalRepository:
    def __init__(self, connection):
        self.conn = connection

    def cadastrar_vendedor(self, vendedor: Vendedor):
        cursor = self.conn.cursor()
        
        # 1. Inserir endereço
        sql_end = """INSERT INTO endereco (logradouro, numero, bairro, cidade, estado, cep) 
                     VALUES (:1, :2, :3, :4, :5, :6) RETURNING id_endereco INTO :7"""
        id_end_var = cursor.var(int)
        cursor.execute(sql_end, [vendedor.endereco.rua, vendedor.endereco.numero, vendedor.endereco.bairro, 
                                 vendedor.endereco.cidade, vendedor.endereco.uf, vendedor.endereco.cep, id_end_var])
        id_endereco = id_end_var.getvalue()[0]

        # 2. Inserir vendedor (Conforme esquema da imagem enviada)
        sql_vend = """INSERT INTO vendedor (nome, cpf, email, telefone, id_endereco, qualificacao) 
                      VALUES (:1, :2, :3, :4, :5, :6) RETURNING id_vendedor INTO :7"""
        id_vend_var = cursor.var(int)
        cursor.execute(sql_vend, [vendedor.nome, vendedor.cpf, vendedor.email, vendedor.telefone, 
                                  id_endereco, vendedor.qualificacao.value, id_vend_var])
        
        self.conn.commit()
        vendedor.id = id_vend_var.getvalue()[0]
        cursor.close()

    def listar_vendedores(self):
        cursor = self.conn.cursor()
        # Fazendo o JOIN com Endereço para buscar os dados completos
        sql = """SELECT v.id_vendedor, v.nome, v.cpf, v.email, v.telefone, v.qualificacao,
                        e.logradouro, e.numero, e.bairro, e.cidade, e.estado, e.cep
                 FROM vendedor v
                 INNER JOIN endereco e ON v.id_endereco = e.id_endereco"""
        cursor.execute(sql)
        
        lista = []
        for row in cursor:
            end = Endereco(rua=row[6], numero=row[7], bairro=row[8], cidade=row[9], uf=row[10], cep=row[11])
            lista.append(Vendedor(id=row[0], nome=row[1], cpf=row[2], email=row[3], telefone=row[4], 
                                  qualificacao=Qualificacao(row[5]), endereco=end))
        cursor.close()
        return lista