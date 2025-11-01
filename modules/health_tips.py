import os
import random
import google.generativeai as genai

# Configuração da API Key
try:
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise TypeError("Variável de ambiente GOOGLE_API_KEY não encontrada.")
    genai.configure(api_key=api_key)
except Exception as e:
    print(f"[-] ERRO CRÍTICO (API Gemini): {e}")

# Fatos fallback
FATOS_LOCAIS = [
    "Beber água é importante para a saúde.",
    "Dormir bem ajuda no funcionamento do corpo.",
    "Caminhar faz bem para o coração.",
    "Alongamentos melhoram a flexibilidade.",
    "Frutas e vegetais são nutritivos.",
    "Lavar as mãos previne doenças.",
    "Controlar o estresse é bom para a mente.",
    "Check-ups são importantes.",
    "Boa postura ajuda as costas.",
    "Proteger-se do sol é saudável."
]

def _fallback_fato_local():
    """Retorna um fato aleatório quando a API falha."""
    return random.choice(FATOS_LOCAIS)

def obter_fato_curioso_pt():

    try:
        #Unico modelo que realmente funcionou.
        model = genai.GenerativeModel('gemini-2.0-flash')
        
        # Prompt simples
        response = model.generate_content(
            "Me diga uma dica curta e útil sobre saúde. Apenas a frase, sem formatação. Responda em português."
        )
        
        if response.text:
            fato = response.text.strip()
            #print(f"[+] Dica gerada com sucesso!")
            return fato
        else:
            #print("[-] Resposta vazia da API, usando fato local")
            return _fallback_fato_local()
            
    except Exception as e:
        print(f"[-] Erro na API, usando fato local: {e}")
        return _fallback_fato_local()