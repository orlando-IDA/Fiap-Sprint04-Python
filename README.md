<div align="center">
<img src="https://play-lh.googleusercontent.com/4Oji2vG102OWkYFUPE9yw0KGjX4BRwv-K0R4CR18sjrUqlSp-li8NwR-Z0RzAiNBCA" alt="Logo HC" style="border-radius: 50%;">
<h1 style="color: #0056b3;">HC Simplifica Saúde</h1>
<p>
<strong>Projeto de Sistema Hospitalar para FIAP</strong>
</p>
<p>
Um sistema de console em Python para gerenciamento de pacientes, consultas e perfis, conectado a um banco de dados Oracle e integrado com a API Gemini do Google.
</p>
</div>

## 👨‍💻 Integrantes

| Nome | RM | 
 | ----- | ----- | 
| Orlando Gonçalves | 561584 | 
| Gabriel Lourenço Martins | 562194 | 

## ✨ Funcionalidades Principais

O sistema permite que os pacientes gerenciem suas informações de saúde de forma simplificada:

* **Autenticação Segura:**

  * Cadastro de novos pacientes com validação de dados.

  * Login seguro usando CPF e senha.

  * Hashing de senhas com `bcrypt` para armazenamento seguro.

* **Gerenciamento de Perfil (Pós-Login):**

  * Editar informações pessoais (nome, e-mail, telefone, data de nascimento).

  * Excluir o perfil de forma segura (remove todos os dados associados).

  * Exportar os dados do perfil para um arquivo `.json` local.

* **Consultas:**

  * Redirecionamento para o portal oficial de agendamento do HC (`webbrowser`).


* **Integração com IA:**

  * Exibe uma **dica de saúde** (via API do Google Gemini) sempre que o paciente faz login.

## 🛠️ Tecnologias Utilizadas

* **Linguagem:** Python 3

* **Banco de Dados:** Oracle Database

* **Driver Python:** `oracledb`

* **Segurança:** `bcrypt` (para hashing de senhas)

* **APIs:** Google Gemini API (para dicas de saúde)

* **Gerenciamento de Senhas (Input):** `getpass`

* **Variáveis de Ambiente:** `python-dotenv`

## 🚀 Como Executar o Projeto

### 1. Pré-requisitos

* Python 3.10 ou superior.

* Acesso a um servidor de banco de dados Oracle (local ou remoto).

* Uma chave de API do Google Gemini.

### 2. Configuração do Ambiente

É necessario configurar as variáveis de ambiente para que o sistema possa se conectar ao banco de dados e à API do Gemini.

Crie um arquivo chamado `.env` na raiz do projeto e adicione as seguintes informações: