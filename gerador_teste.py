import os 
from dotenv import load_dotenv
from langchain_openai import AzureChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

def gerar_testes_unitarios(caminho_arquivo):
    print("Iniciando a geração de testes...")
    load_dotenv()

    try:
        with open(caminho_arquivo, "r", encoding="utf-8") as f:
            codigo_fonte = f.read()
    except FileNotFoundError:
        return False
    except Exception as e:
        print(f"Erro ao ler o arquivo: {e}")
        return False
    
    try:
        llm = AzureChatOpenAI(
            azure_deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME"),
            temperature = 0.0,
            api_version = os.getenv("AZURE_OPENAI_API_VERSION")
        )
    except Exception as e:
        print(f"Erro ao configurar o modelo da Azure. Verique as credenciais no ambiente .env. Detalhes {e}")
        return False
    
    template_string = """
    Você é um programador Python especialista em testes de software.
    Sua tarefa é criar testes unitários usando a biblioteca pytest para o seguinte código Python.

    Regras a seguir:
    1. O arquivo de teste DEVE começar com a linha `import pytest`.
    2. Crie funções de teste seguindo o padrão `def test_*`.
    3. Para cada função no código, crie pelo menos um teste para um caso de sucesso (o caminho feliz).
    4. Crie também testes para casos de falha ou casos extremos (ex: entradas inválidas, divisão por zero, etc.).
    5. Retorne APENAS o código Python puro, sem nenhuma explicação ou texto adicional.

    Aqui está o código para o qual você deve criar os testes:
    --- CÓDIGO ---
    {codigo}
    --- FIM DO CÓDIGO ---
    """

    prompt_template = ChatPromptTemplate.from_template(template_string)

    chain = prompt_template | llm

    print("A IA está a pensar e a gerar os testes... Aguarde, por favor")
    try:
        resposta = chain.invoke({"codigo": codigo_fonte})
        codigo_testes = resposta.content
    except Exception as e: 
        print(f"Erro durante a chamada a API da Azure: {e}")
        return False
    
    nome_base = os.path.basename(caminho_arquivo)
    nome_arquivo_teste = f"test_{nome_base}"

    try:
        with open(nome_arquivo_teste, 'w', encoding='utf-8') as f:
            f.write(codigo_testes)
    except Exception as e:
        print(f"Erro ao salvar o arquivo de testes: {e}")
        return False
    
if __name__ == "__main__":
    caminho_do_arquivo = input("Por favor, insira o nome do arquivo Python que deseja testar (ex: calculadora.py): ")
    gerar_testes_unitarios(caminho_do_arquivo)