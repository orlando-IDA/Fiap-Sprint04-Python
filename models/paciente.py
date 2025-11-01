class Paciente:
    """
    Classe que representa um paciente no sistema.
    Think: é como uma "ficha" com todos os dados de uma pessoa.
    """
    
    def __init__(self, codigo, nome, cpf, data_nascimento, telefone, email):
        """
        Construtor da classe Paciente.
        
        Args:
            codigo (int): ID único do paciente no banco
            nome (str): Nome completo do paciente
            cpf (str): CPF (11 dígitos)
            data_nascimento (str): Data de nascimento
            telefone (str): Número de telefone
            email (str): Endereço de email
        """
        self.codigo = codigo
        self.nome = nome
        self.cpf = cpf
        self.data_nascimento = data_nascimento
        self.telefone = telefone
        self.email = email
    
    def __str__(self):
        """Representação em string do paciente (útil para debug)"""
        return f"Paciente {self.codigo}: {self.nome} ({self.cpf})"