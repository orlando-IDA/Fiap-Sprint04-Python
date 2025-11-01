import oracledb
import os
from dotenv import load_dotenv

# Carrega variáveis de ambiente do arquivo .env
load_dotenv()

class DatabaseConnection:
    
    #Classe responsável por gerenciar a conexão com o banco de dados Oracle.
   
    def __init__(self):
        """
        Construtor que inicializa a conexão com o banco de dados.
        Usa variáveis de ambiente para segurança (não expor senhas no código)
        """
        try:
            self.connection = oracledb.connect(
                user=os.getenv('DB_USER', 'seu_usuario'),
                password=os.getenv('DB_PASSWORD', 'sua_senha'),
                dsn=os.getenv('DB_DSN', 'localhost:1521/xe')
            )
            print("[+] Conexão com o banco aberta!")
        except Exception as e:
            print(f"[-] Erro ao conectar com o banco: {e}")
            raise
    
    def execute_query(self, query, params=None):
        """
        Args:
            query (str): A query SQL a ser executada
            params (dict): Parâmetros para a query (opcional)
            
        Returns:
            list: Resultados se for SELECT, None para outras operações
        """
        try:
            cursor = self.connection.cursor()
            
            # Executa a query com os parâmetros
            cursor.execute(query, params or {})
            
            # Se for SELECT, retorna os resultados
            if query.strip().upper().startswith('SELECT'):
                return cursor.fetchall()
            else:
                # Para INSERT/UPDATE/DELETE, confirma a transação
                self.connection.commit()
                return None
                
        except Exception as e:
            # Em caso de erro, desfaz qualquer alteração
            self.connection.rollback()
            print(f"[-] Erro executando query: {e}")
            raise
    
    def close_connection(self):
        """Fecha a conexão com o banco de dados"""
        if self.connection:
            self.connection.close()
            print("[+] Conexão com o banco fechada!")