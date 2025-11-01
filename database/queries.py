"""
Arquivo que contém TODAS as queries SQL do sistema.
Think: é como um livro de receitas - só tem as instruções, não sabe executá-las.
"""

QUERIES = {
    # ========== AUTENTICAÇÃO ==========
    'login_paciente': """
        SELECT 
            ul.senha_hash, 
            ul.codigo_usuario, 
            p.codigo_paciente, 
            p.nome_paciente, 
            ul.ativo,
            ul.tentativas_login
        FROM usuario_login ul
        JOIN paciente p ON ul.cpf_paciente = p.cpf_paciente
        WHERE ul.cpf_paciente = :cpf
    """,
    
    'atualizar_ultimo_login': """
        UPDATE usuario_login 
        SET 
            ultimo_login = SYSDATE, 
            tentativas_login = 0
        WHERE codigo_usuario = :codigo_usuario
    """,
    
    'incrementar_tentativas_login': """
        UPDATE usuario_login 
        SET tentativas_login = tentativas_login + 1
        WHERE codigo_usuario = :codigo_usuario
    """,
    
    # ========== CADASTRO ==========
    'verificar_cpf_existente': """
        SELECT COUNT(*) FROM paciente WHERE cpf_paciente = :cpf
    """,
    
    'verificar_email_existente': """
        SELECT COUNT(*) FROM paciente WHERE email = :email
    """,

    'criar_paciente': """
        INSERT INTO paciente (
            codigo_paciente, 
            nome_paciente, 
            cpf_paciente, 
            data_nascimento_paciente, 
            telefone_contato, 
            email, 
            data_cadastro
        ) VALUES (
            seq_paciente.NEXTVAL, 
            :nome, 
            :cpf, 
            TO_DATE(:data_nascimento, 'YYYY-MM-DD'), 
            :telefone, 
            :email, 
            SYSDATE
        )
    """,
    
    'criar_usuario_login': """
        INSERT INTO usuario_login (
            codigo_usuario, 
            cpf_paciente, 
            senha_hash, 
            data_criacao,
            ativo, 
            tentativas_login
        ) VALUES (
            seq_usuario.NEXTVAL, 
            :cpf, 
            :senha_hash, 
            SYSDATE,
            'S', 
            0
        )
    """,
    
    # ========== PACIENTE ==========
    'buscar_paciente_por_id': """
        SELECT * FROM paciente WHERE codigo_paciente = :id
    """,

    'buscar_dados_perfil': """
        SELECT 
            nome_paciente, 
            email, 
            telefone_contato, 
            data_nascimento_paciente
        FROM paciente 
        WHERE codigo_paciente = :id_paciente
    """,

    'atualizar_nome_paciente': """
        UPDATE paciente 
        SET nome_paciente = :novo_nome 
        WHERE codigo_paciente = :id_paciente
    """,

    'atualizar_email_paciente': """
        UPDATE paciente 
        SET email = :novo_email 
        WHERE codigo_paciente = :id_paciente
    """,

    'atualizar_telefone_paciente': """
        UPDATE paciente 
        SET telefone_contato = :novo_telefone 
        WHERE codigo_paciente = :id_paciente
    """,

    'atualizar_data_nascimento_paciente': """
        UPDATE paciente 
        SET data_nascimento_paciente = TO_DATE(:nova_data, 'YYYY-MM-DD') 
        WHERE codigo_paciente = :id_paciente
    """,
    
    'verificar_email_existente': """
    SELECT COUNT(*) FROM paciente WHERE email = :email
    """,

    'verificar_email_outro_usuario': """
    SELECT COUNT(*) FROM paciente 
    WHERE email = :email AND codigo_paciente != :id_paciente
    """,

# ========== DELETAR PERFIL ==========
    'deletar_consultas': """
        DELETE FROM consulta WHERE codigo_paciente = :id_paciente
    """,
    
    'deletar_consultas_online': """
        DELETE FROM consulta_online WHERE codigo_paciente = :id_paciente
    """,

    'deletar_interacoes': """
        DELETE FROM interacao_paciente WHERE codigo_paciente = :id_paciente
    """,

    'deletar_usuario_login': """
        DELETE FROM usuario_login 
        WHERE cpf_paciente = (
            SELECT cpf_paciente 
            FROM paciente 
            WHERE codigo_paciente = :id_paciente
        )
    """,

    'deletar_perfil_paciente': """
        DELETE FROM paciente WHERE codigo_paciente = :id_paciente
    """,
}