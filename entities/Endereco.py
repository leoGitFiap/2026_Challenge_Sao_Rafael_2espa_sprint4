class Endereco:
    def __init__(self, rua: str, numero: str, bairro: str, cidade: str, uf: str, cep: str, complemento: str = ""):
        if not rua or not rua.strip():
            raise ValueError("A rua é obrigatória.")
        if not cep or not cep.strip():
            raise ValueError("O CEP é obrigatório.")
            
        self.rua = rua
        self.numero = numero
        self.complemento = complemento
        self.bairro = bairro
        self.cidade = cidade
        self.uf = uf
        self.cep = cep