import bcrypt
import re
from datetime import datetime
from database import queries
import models.paciente as paciente_model

Paciente = paciente_model.Paciente


class Authentication:
    
    def __init__(self, db_connection):
        """
        Construtor que recebe a conexão com o banco.
        
        Args:
            db_connection: Instância de DatabaseConnection para executar queries
        """
        self.db = db_connection
        self.queries = queries.QUERIES  # Acessa todas as queries SQL
        
    def validar_nome(self, nome):
        """
        Valida se o nome tem pelo menos 3 caracteres.
        
        Args:
            nome (str): Nome a ser validado
        Returns:
            bool: True se for válido, False caso contrário
        """
        return len(nome) >= 3

    
    def validar_cpf(self, cpf):
        """
        Valida se o CPF tem formato correto (11 dígitos numéricos).
        
        Args:
            cpf (str): CPF a ser validado
            
        Returns:
            bool: True se for válido, False caso contrário
        """
        return cpf.isdigit() and len(cpf) == 11
    
    def validar_email(self, email):
        """
        Valida se o email tem formato correto usando regex.
            
        Returns:
            bool: True se for válido, False caso contrário
        """
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    def cpf_existe(self, cpf):
        """
        Verifica se um CPF já está cadastrado no sistema.
        """
        try:
            resultado = self.db.execute_query(
                self.queries['verificar_cpf_existente'],
                {'cpf': cpf}
            )
            
            # DEBUG: Mostra o resultado da consulta
            print(f"[+] DEBUG cpf_existe('{cpf}')")
            print(f"[+] Resultado da query: {resultado}")
            print(f"[+] Tipo do resultado: {type(resultado)}")
            if resultado:
                print(f"[+] Primeiro elemento: {resultado[0]}")
                print(f"[+] Valor count: {resultado[0][0]}")
            
            return resultado[0][0] > 0 if resultado else False
            
        except Exception as e:
            print(f"[-] Erro ao verificar CPF: {e}")
            return True  # Em caso de erro, assume que existe (por segurança)
    
    def email_existe(self, email):
        """
        Verifica se um email já está cadastrado no sistema.
        
        Args:
            email (str): Email a verificar
            
        Returns:
            bool: True se já existe, False se não existe
        """
        try:
            resultado = self.db.execute_query(
                self.queries['verificar_email_existente'],
                {'email': email}
            )
            return resultado[0][0] > 0
        except Exception as e:
            print(f"Erro ao verificar email: {e}")
            return True
    
    def login(self, cpf, senha):
        """
        Realiza o login de um paciente.
        
        Args:
            cpf (str): CPF do paciente
            senha (str): Senha em texto puro
            
        Returns:
            Paciente: Objeto paciente se login bem-sucedido, None se falhar
        """
        try:
            # 1. Busca dados de login no banco
            resultado = self.db.execute_query(
                self.queries['login_paciente'],
                {'cpf': cpf}
            )
            
            # 2. Se não encontrou o CPF
            if not resultado:
                print("[-] CPF não encontrado!")
                return None
            
            # 3. Extrai dados do resultado
            senha_hash, codigo_usuario, codigo_paciente, nome_paciente, ativo, tentativas = resultado[0]
            
            # 4. Verifica se conta está ativa
            if ativo != 'S':
                print("[-] Conta desativada! Entre em contato com o suporte.")
                return None
            
            # 5. Verifica se excedeu tentativas
            if tentativas >= 5:
                print("[-] Conta bloqueada por excesso de tentativas!")
                return None
            
            # 6. Verifica a senha
            if bcrypt.checkpw(senha.encode(), senha_hash.encode()):
                # 7. Atualiza último login e zera tentativas
                self.db.execute_query(
                    self.queries['atualizar_ultimo_login'],
                    {'codigo_usuario': codigo_usuario}
                )
                
                # 8. Busca dados completos do paciente
                paciente_data = self.db.execute_query(
                    self.queries['buscar_paciente_por_id'],
                    {'id': codigo_paciente}
                )[0]
                
                # 9. Retorna objeto Paciente
                return Paciente(
                    codigo=paciente_data[0],
                    nome=paciente_data[1],
                    cpf=paciente_data[2],
                    data_nascimento=paciente_data[3],
                    telefone=paciente_data[4],
                    email=paciente_data[5]
                )
            else:
                # 10. Senha incorreta - incrementa tentativas
                self.db.execute_query(
                    self.queries['incrementar_tentativas_login'],
                    {'codigo_usuario': codigo_usuario}
                )
                print("[-] Senha incorreta!")
                return None
                
        except Exception as e:
            print(f"[-] Erro durante login: {e}")
            return None
    
    def cadastrar_paciente(self, dados_paciente):
        """
        Cadastra um novo paciente no sistema.
        
        Args:
            dados_paciente (dict): Dicionário com dados do paciente
            
        Returns:
            bool: True se cadastro bem-sucedido, False se falhar
        """
        try:
            # 1. Extrai dados do dicionário
            nome = dados_paciente['nome']
            cpf = dados_paciente['cpf']
            data_nascimento = dados_paciente['data_nascimento']
            telefone = dados_paciente['telefone']
            email = dados_paciente['email']
            senha = dados_paciente['senha']
            
            # 2. Validações básicas
            
            if not self.validar_nome(nome):
                print(" [-] Nome deve conter pelo menos 3 caracteres! -> class Auth")
                return False
            
            if not self.validar_cpf(cpf):
                print("[-] CPF inválido! -> class Auth")
                return False
            
            if not self.validar_email(email):
                print("[-] Email inválido! -> class Auth")
                return False
            
            if self.cpf_existe(cpf):
                print("[-] CPF já cadastrado! -> class Auth")
                return False
            
            if self.email_existe(email):
                print("[-] Email já cadastrado! -> class Auth")
                return False
            
            # 3. Criptografa a senha
            senha_hash = bcrypt.hashpw(senha.encode(), bcrypt.gensalt()).decode()
            
            # 4. Insere paciente na tabela paciente
            self.db.execute_query(
                self.queries['criar_paciente'],
                {
                    'nome': nome,
                    'cpf': cpf,
                    'data_nascimento': data_nascimento,
                    'telefone': telefone,
                    'email': email
                }
            )
            
            # 5. Insere usuário na tabela de login
            self.db.execute_query(
                self.queries['criar_usuario_login'],
                {
                    'cpf': cpf,
                    'senha_hash': senha_hash
                }
            )
            
            print("[+] Paciente cadastrado com sucesso!")
            return True
            
        except Exception as e:
            print(f"[-] Erro durante cadastro: {e}")
            return False