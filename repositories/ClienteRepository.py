import oracledb
from entities.Cliente import Cliente
from entities.Endereco import Endereco
from entities.enums import Status

class ClienteRepository:
    def __init__(self, connection):
        self.conn = connection

    def cadastrar(self, cliente: Cliente):
        cursor = self.conn.cursor()
        
        # CORREÇÃO AQUI: Trocando 'rua' por 'logradouro' e 'estado' no SQL
        sql_end = """INSERT INTO endereco (logradouro, numero, bairro, cidade, estado, cep) 
                     VALUES (:1, :2, :3, :4, :5, :6) RETURNING id_endereco INTO :7"""
        id_end_var = cursor.var(int)
        cursor.execute(sql_end, [cliente.endereco.rua, cliente.endereco.numero, cliente.endereco.bairro, 
                                 cliente.endereco.cidade, cliente.endereco.uf, cliente.endereco.cep, id_end_var])
        id_endereco = id_end_var.getvalue()[0]

        # Inserir cliente
        sql_cli = """INSERT INTO cliente (nome, cpf, email, telefone, status, id_endereco) 
                     VALUES (:1, :2, :3, :4, :5, :6) RETURNING id_cliente INTO :7"""
        id_cli_var = cursor.var(int)
        cursor.execute(sql_cli, [cliente.nome, cliente.cpf, cliente.email, cliente.telefone, 
                                 cliente.status.value, id_endereco, id_cli_var])
        self.conn.commit()
        cliente.id = id_cli_var.getvalue()[0]
        cursor.close()

    def atualizar_status(self, id_cliente: int, novo_status: Status):
        cursor = self.conn.cursor()
        cursor.execute("UPDATE cliente SET status = :1 WHERE id_cliente = :2", [novo_status.value, id_cliente])
        self.conn.commit()
        cursor.close()

    def listar_todos(self):
        cursor = self.conn.cursor()
        # CORREÇÃO AQUI: Trocando 'e.rua' e 'e.estado' por 'e.logradouro' e 'e.estado' no SELECT
        sql = """SELECT c.id_cliente, c.nome, c.cpf, c.email, c.telefone, c.status, 
                        e.logradouro, e.numero, e.bairro, e.cidade, e.estado, e.cep 
                 FROM cliente c INNER JOIN endereco e ON c.id_endereco = e.id_endereco"""
        cursor.execute(sql)
        lista = []
        for row in cursor:
            # O row[6] puxa o LOGRADOURO e passa para 'rua', o row[10] puxa o ESTADO e passa para 'uf'
            end = Endereco(rua=row[6], numero=row[7], bairro=row[8], cidade=row[9], uf=row[10], cep=row[11])
            lista.append(Cliente(id=row[0], nome=row[1], cpf=row[2], email=row[3], telefone=row[4], status=Status(row[5]), endereco=end))
        cursor.close()
        return lista