from database import queries
import re
import json
import os


class PerfilManager:
    def __init__(self, db_connection):
        self.db = db_connection
        self.queries = queries.QUERIES
        
        
        
    def validar_email(self, email):
        """Validação de email do auth.py"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None

    def buscar_dados_paciente (self, id_paciente):
        try:
            resultado = self.db.execute_query(
                self.queries['buscar_dados_perfil'],
                {'id_paciente': id_paciente}
            )
            if resultado:
                return {
                    'nome': resultado[0][0],
                    'email': resultado[0][1],
                    'telefone': resultado[0][2],
                    'data_nascimento': resultado[0][3].strftime('%Y-%m-%d')
                }
            return None
        except Exception as e:
            print(f"[-] Erro ao buscar dados do paciente: {e}")
            return None
    def atualizar_nome(self, id_paciente, novo_nome):
        try:
            self.db.execute_query(
                self.queries['atualizar_nome_paciente'],
                {'id_paciente': id_paciente, 'novo_nome': novo_nome}
            )
            return True
        except Exception as e:
            print(f"[-] Erro ao atualizar nome: {e}")
            return False

    def atualizar_email(self, id_paciente, novo_email):
        try:
            if not self.validar_email(novo_email):
                print("[-] E-mail com formato tente @ e . inválido.")
                return False
            self.db.execute_query(
                self.queries['atualizar_email_paciente'],
                {'id_paciente': id_paciente, 'novo_email': novo_email}
            )
            return True
        except Exception as e:
            print(f"[-] Erro ao atualizar e-mail: {e}")
            return False

    def atualizar_telefone(self, id_paciente, novo_telefone):
        try:
            self.db.execute_query(
                self.queries['atualizar_telefone_paciente'],
                {'id_paciente': id_paciente, 'novo_telefone': novo_telefone}
            )
            return True
        except Exception as e:
            print(f"[-] Erro ao atualizar telefone: {e}")
            return False

    def atualizar_data_nascimento(self, id_paciente, nova_data_nascimento):
        try:
            self.db.execute_query(
                self.queries['atualizar_data_nascimento_paciente'],
                {'id_paciente': id_paciente, 'nova_data': nova_data_nascimento}
            )
            return True
        except Exception as e:
            print(f"[-] Erro ao atualizar data de nascimento: {e}")
            return False
        
    def email_pertence_a_outro_usuario(self, email, id_paciente):
        """Verifica se o email já está em uso por outro paciente"""
        try:
            resultado = self.db.execute_query(
                self.queries['verificar_email_outro_usuario'],
                {'email': email, 'id_paciente': id_paciente}
            )
            if resultado and resultado[0][0] > 0:
                return True
            print(f"[-] Erro e-mail pertence a outro usuário: {e}")
        except Exception as e:
            print(f"[-] Erro e-mail pertence a outro usuario: {e}")
            return False
        
    def deletar_registros_dependentes(self, id_paciente):
        """Deleta consultas, consultas_online e interacoes_paciente (tabelas dependentes)"""
        try:
            self.db.execute_query(
                self.queries['deletar_consultas'],
                {'id_paciente': id_paciente}
            )
            self.db.execute_query(
                self.queries['deletar_consultas_online'],
                {'id_paciente': id_paciente}
            )
            self.db.execute_query(
                self.queries['deletar_interacoes'],
                {'id_paciente': id_paciente}
            )
            return True
        except Exception as e:
     
            print(f"[-] Erro ao deletar registros dependentes (consultas, interações): {e}")
            return False

    def deletar_usuario_login(self, id_paciente):
        try:
            self.db.execute_query(
                self.queries['deletar_usuario_login'],
                {'id_paciente': id_paciente}
            )
            return True
        except Exception as e:
            print(f"[-] Erro ao deletar usuário de login: {e}")
            return False
        
    def deletar_perfil_paciente(self, id_paciente):
        try:
            self.db.execute_query(
                self.queries['deletar_perfil_paciente'],
                {'id_paciente': id_paciente}
            )
            return True
        except Exception as e:
            print(f"[-] Erro ao deletar perfil do paciente: {e}")
            return False
        

    def perfil_export_json(self, id_paciente):
        """Exporta os dados do perfil do paciente em formato JSON e salva na raiz do projeto."""
        try:
            dados = self.buscar_dados_paciente(id_paciente)
            
            if dados:
                nome_paciente_formatado = dados.get('nome', 'dados_perfil').replace(' ', '_').lower()
                
                nome_arquivo = f"perfil_{id_paciente}_{nome_paciente_formatado}.json"
                
                perfil_json_string = json.dumps(dados, indent=4, ensure_ascii=False)
                
                with open(nome_arquivo, "w", encoding="utf-8") as f:
                    f.write(perfil_json_string)
                
                print(f"[+] Dados do perfil exportados com sucesso para: {os.path.abspath(nome_arquivo)}")
                return True
            else:
                print(f"[-] Nenhum dado encontrado para o paciente ID {id_paciente}")
                return False
        
        except Exception as e:
            print(f"[-] Erro ao exportar perfil para JSON: {e}")
            return False
