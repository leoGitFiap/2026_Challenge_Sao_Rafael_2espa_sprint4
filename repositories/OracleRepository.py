import sys
import oracledb

from entities.Cliente import Cliente

# ==========================================
# CAMADA DE ACESSO A DADOS (REPOSITORY)
# ==========================================

class OracleRepository:
    """Gerencia a persistência de dados utilizando o Oracle Database."""

    def __init__(self):
        self.user = "rm559623"
        self.password = "070104"
        # O DSN geralmente segue o formato "host:porta/serviço"
        self.dsn = "oracle.fiap.com.br:1521/orcl" 
        self.connection = None

    def conectar(self):
        """Estabelece a conexão com o banco de dados Oracle."""
        try:
            self.connection = oracledb.connect(
                user=self.user, password=self.password, dsn=self.dsn
            )
            print("[INFO] Conexão com o banco de dados estabelecida.")
        except oracledb.Error as e:
            print(f"[ERRO] Falha ao conectar ao Oracle: {e}")
            sys.exit(1)

    def salvar_cliente_com_endereco(self, cliente, dados_endereco):
        """
        Realiza a inserção de endereço e cliente numa única transação.
        Garante integridade referencial utilizando Sequence para o ID de endereço.
        """
        cursor = self.connection.cursor()
        try:
            cursor.execute("SELECT SQ_ENDERECO.NEXTVAL FROM DUAL")
            id_end = cursor.fetchone()[0]

            sql_end = """INSERT INTO ENDERECO (ID_ENDERECO, LOGRADOURO, NUMERO, BAIRRO, CIDADE, ESTADO, CEP)
                         VALUES (:1, :2, :3, :4, :5, :6, :7)"""
            cursor.execute(sql_end, [id_end] + dados_endereco)

            sql_cli = """INSERT INTO cliente (nome, cpf, email, telefone, id_endereco, status)
                         VALUES (:1, :2, :3, :4, :5, :6)"""
            cursor.execute(sql_cli, (
                cliente.nome,
                cliente.cpf,
                cliente.email,
                cliente.telefone,
                id_end,
                cliente.status
            ))

            self.connection.commit()
            print("[INFO] Operação de persistência concluída com sucesso.")
        except Exception as e:
            self.connection.rollback()
            print(f"[ERRO] Transação revertida. Detalhes: {e}")
            raise e
        finally:
            cursor.close()

    def obter_todos_clientes(self):
        """Retorna uma lista contendo todos os clientes cadastrados na base."""
        cursor = self.connection.cursor()
        clientes = []
        try:
            cursor.execute("SELECT NOME, TELEFONE, EMAIL, CPF FROM Cliente")
            for row in cursor:
                clientes.append(Cliente(nome=row[0], telefone=row[1], email=row[2], cpf=row[3]))
            return clientes
        except oracledb.Error as e:
            print(f"[ERRO] Falha na consulta de clientes: {e}")
            return []
        finally:
            cursor.close()

    def buscar_cliente_por_id(self, id_cliente):
        """Recupera os dados básicos de um cliente específico através de sua chave primária."""
        cursor = self.connection.cursor()
        try:
            cursor.execute("SELECT NOME, EMAIL, TELEFONE FROM cliente WHERE id_cliente = :1", [id_cliente])
            row = cursor.fetchone()
            if row:
                return {'nome': row[0], 'email': row[1], 'telefone': row[2]}
            return None
        finally:
            cursor.close()

    def copiar_para_prospectante(self, id_cliente, dados_prospectante):
        """
        Insere os dados de um cliente existente na tabela de prospectantes.
        Mantém o registro original intacto na tabela de origem.
        """
        cursor = self.connection.cursor()
        try:
            sql_insert = """INSERT INTO prospectante (nome, email, telefone, area_de_interesse)
                            VALUES (:1, :2, :3, :4)"""
            cursor.execute(sql_insert, (
                dados_prospectante['nome'],
                dados_prospectante['email'],
                dados_prospectante['telefone'],
                dados_prospectante['area_de_interesse']
            ))

            self.connection.commit()
        except Exception as e:
            self.connection.rollback()
            raise e
        finally:
            cursor.close()