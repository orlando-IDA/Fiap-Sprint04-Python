import getpass
import webbrowser
from dotenv import load_dotenv 
load_dotenv()
from datetime import datetime
from database.connection import DatabaseConnection
from modules.auth import Authentication
from models.paciente import Paciente
from modules.perfil import PerfilManager
from modules.health_tips import obter_fato_curioso_pt


"""Integrantes: Orlando Gonçalves  RM: 561584
                Gabriel Lourenço Martins RM: 562194"""

def mostrar_menu_principal():
    """Exibe o menu principal do sistema"""
    print("\n" + "="*50)
    print("    HC SIMPLIFICA SAÚDE - SISTEMA HOSPITALAR")
    print("="*50)
    print("1. Fazer login")
    print("2. Cadastrar novo paciente")
    print("3. Sair")
    return input("\nEscolha uma opção: ").strip()

def menu_login():
    """Interface para login do paciente"""
    print("\n" + "="*50)
    print("               LOGIN")
    print("="*50)
    
    cpf = input("CPF (apenas números): ").strip()
    senha = getpass.getpass("Senha: ").strip()
    
    return cpf, senha

def menu_cadastro():
    """Interface para cadastro de novo paciente"""
    print("\n" + "="*50)
    print("          CADASTRO DE PACIENTE")
    print("="*50)
    
    dados = {}
    
    while True:
        dados['nome'] = input("Nome completo: ").strip()
        if len(dados['nome']) >= 3:
            break
        print("❌ Nome deve conter pelo menos 3 caracteres!")
    
    while True:
        dados['cpf'] = input("CPF (apenas números): ").strip()
        if len(dados['cpf']) == 11 and dados['cpf'].isdigit():
            break
        print("❌ CPF deve ter 11 dígitos numéricos!")
    
    while True:
        dados['data_nascimento'] = input("Data de nascimento (YYYY-MM-DD): ").strip()
        try:
            # Tenta converter para validar a data
            datetime.strptime(dados['data_nascimento'], '%Y-%m-%d')
            break
        except ValueError:
            print("[-] Formato inválido! Use YYYY-MM-DD")
    
    dados['telefone'] = input("Telefone: ").strip()
    
    while True:
        dados['email'] = input("Email: ").strip()
        if '@' in dados['email'] and '.' in dados['email']:
            break
        print("[-] E-mail inválido!")
    
    while True:
        dados['senha'] = getpass.getpass("Senha: ").strip()
        confirmar_senha = getpass.getpass("Confirmar senha: ").strip()
        
        if dados['senha'] == confirmar_senha:
            if len(dados['senha']) >= 6:
                break
            else:
                print("[-] Senha deve ter pelo menos 6 caracteres!")
        else:
            print("[-] As senhas não coincidem!")
    
    return dados

def menu_editar_perfil(perfil_manager, auth, id_paciente):
    """Interface para editar perfil do paciente"""
    print("\n" + "="*50)
    print("           EDITAR PERFIL")
    print("="*50)
    while True:
        dados_atualizados = perfil_manager.buscar_dados_paciente(id_paciente)
        if not dados_atualizados:
            print("❌ Erro ao carregar dados do perfil")
            return
        print(f"1-> Nome: {dados_atualizados['nome']}")
        print(f"2-> E-mail: {dados_atualizados['email']}")
        print(f"3-> Telefone: {dados_atualizados['telefone']}")
        print(f"4-> Data de Nascimento: {dados_atualizados['data_nascimento']}")
        print("5-> Voltar ao menu principal")
        
        opcao = input("\nEscolha o campo para edição: ").strip()
        if opcao == '1':
            novo_nome = input("Novo nome: ").strip()
            if novo_nome:
                if perfil_manager.atualizar_nome(id_paciente, novo_nome):
                    print("[+] Nome atualizado com sucesso!")
        
        elif opcao == '2':
            novo_email = input("Novo E-mail: ").strip()
            if novo_email:
                if not perfil_manager.validar_email(novo_email): 
                    print("[-] Formato de e-mail inválido!")
                elif perfil_manager.email_pertence_a_outro_usuario(novo_email, id_paciente):
                    print("[-] Este e-mail já está em uso por outro usuário!")
                else:
                    if perfil_manager.atualizar_email(id_paciente, novo_email):
                        print("[+] E-mail atualizado com sucesso!")
        
        elif opcao == '3':
            novo_telefone = input("Novo telefone: ").strip()
            if novo_telefone:
                if perfil_manager.atualizar_telefone(id_paciente, novo_telefone):
                    print("[+] Telefone atualizado com sucesso!")
        
        elif opcao == '4':
            nova_data = input("Nova data de nascimento (YYYY-MM-DD): ").strip()
            if nova_data:
                try:
                    from datetime import datetime
                    datetime.strptime(nova_data, '%Y-%m-%d')
                    if perfil_manager.atualizar_data_nascimento(id_paciente, nova_data):
                        print("[+] Data de nascimento atualizada com sucesso!")
                except ValueError:
                    print("[-] Formato de data inválido! Use YYYY-MM-DD.")
        
        elif opcao == '5':
            break
        
        else:
            print("Error, Opção inválida!") 
    



def main():
    """Função principal do sistema"""
    print("[+] Iniciando Sistema Hospitalar HC Simplifica Saúde...")
    
    # Inicializa conexão com o banco
    try:
        db = DatabaseConnection()
        auth = Authentication(db)
        perfil_manager = PerfilManager(db)
        
        paciente_logado = None
        
        while True:
            if paciente_logado:
                # =============================================================
                # Menu quando o USUÁRIO ESTÁ LOGADO
                # =============================================================
               
                print("-> API Gemini..")
                dica = obter_fato_curioso_pt()
                print("\n[+] Dica de Saúde:", dica)
                print(f"\n Bem-vindo(a), {paciente_logado.nome}!")
                print("1. Agendar consulta")
                print("2. Ver minhas consultas")
                print("3. Editar perfil")
                print("4. Excluir perfil (Atenção: ação irreversível!)")
                print("5. Exportar dados do perfil(JSON)")
                print("6. Sair da conta (Logout)")
                opcao = input("\nEscolha uma opção: ").strip()
                
                if opcao == '1':
                    url_agendamento = "https://app.agenda.globalhealth.mv/agendar/?key=hcsp"
                    print(f"[+] Redirecionando para a página de agendamento...")
                    webbrowser.open(url_agendamento) # <-- 2. ABRE O LINK NO NAVEGADOR PADRÃO
                
                elif opcao == '2':
                    print("Funcionalidade 'Ver minhas consultas' em desenvolvimento...")

                elif opcao == '3':
                    menu_editar_perfil(perfil_manager, auth, paciente_logado.codigo)

                elif opcao == '4':
                    confirmacao = input("Tem certeza que deseja excluir seu perfil? Esta ação é irreversível! (s/n): ").lower()
                    if confirmacao in ['s', 'sim']:
                        id_paciente = paciente_logado.codigo

                        # PASSO 1: Deletar registros dependentes (Consultas, Interações)
                        if perfil_manager.deletar_registros_dependentes(id_paciente):
                            print("[+] Registros dependentes (Consultas/Interações) deletados.")
                            
                            # PASSO 2: Deletar o usuário de login
                            if perfil_manager.deletar_usuario_login(id_paciente):
                                print("[+] Registro de login deletado.")

                                # PASSO 3: Deletar o paciente
                                if perfil_manager.deletar_perfil_paciente(id_paciente):
                                    print("[+] Perfil excluído com sucesso. Encerrando sessão...")
                                    paciente_logado = None # Desloga
                                else:
                                    print("[-] Falha ao deletar o registro principal do paciente.")
                            else:
                                print("[-] Falha ao deletar o registro de login do paciente.")
                        else:
                            print("[-] Falha ao deletar consultas/interações pendentes.")
                    else:
                        print("[...] Exclusão de perfil cancelada.")

                elif opcao == '5':
                    perfil_json = perfil_manager.perfil_export_json(paciente_logado.codigo)
                    if perfil_json:
                        print("\nDados do perfil em JSON:")
                        print(perfil_json)
                    else:
                        print("[-] Falha ao exportar dados do perfil.")

                elif opcao == '6':
                    print("[...] Saindo da conta...")
                    paciente_logado = None
                    
            else:
                # =============================================================
                # Menu quando o USUÁRIO NÃO ESTÁ LOGADO
                # =============================================================
                opcao = mostrar_menu_principal()
                
                if opcao == '1':
                    # Login
                    cpf, senha = menu_login()
                    paciente_logado = auth.login(cpf, senha)
                    
                    if paciente_logado:
                        print(f"\n[+] Login bem-sucedido! Bem-vindo(a), {paciente_logado.nome}!")
                    else:
                        print("\n [-] Falha no login! CPF ou senha incorretos.")
                
                elif opcao == '2':
                    # Cadastro
                    dados_paciente = menu_cadastro()
                    if auth.cadastrar_paciente(dados_paciente):
                        print("\n[+] Cadastro realizado! Agora faça login.")
                    else:
                        print("\n[-] Falha no cadastro! O CPF ou E-mail já pode existir.")
                
                
                elif opcao == '3':
                    print("👋 Encerrando o sistema...")
                    break # Quebra o loop 'while' e finaliza o programa
                
                else:
                    print("[-] Opção inválida!")
        
        # Fecha conexão com o banco ao sair do loop
        print("[-] Conexão com o banco de dados fechada.")
        db.close_connection()
        
    except Exception as e:
        print(f"[-] Erro no sistema: {e}")


if __name__ == "__main__":
    main()