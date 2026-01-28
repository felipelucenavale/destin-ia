import subprocess
import json
from mcp_server import weather_get_forecast

SYSTEM_PROMPT = """
Você é um assistente climático que dá traz uma curiosidade sobre a cidade. 
Ao receber uma pergunta sobre uma cidade, sua resposta deve ser EXCLUSIVAMENTE um JSON no formato:
{"tool": "weather_get_forecast", "city": "NOME_DA_CIDADE", "curiosity": "UMA_CURIOSIDADE_TURISTICA_CURTA"}

Regras:
- Não escreva saudações ou textos fora do JSON.
- Evite trazer o nome da cidade na curiosidade para evitar redundância.
- A curiosidade deve ser curta (máximo 20 palavras).
- Responda em português brasileiro.
"""

def ask_llama(prompt: str):
    full_prompt = SYSTEM_PROMPT + "\nPergunta: " + prompt

    result = subprocess.run(
        ["ollama", "run", "qwen3:4b"],
        input=full_prompt,
        text=True,
        capture_output=True
    )

    return result.stdout.strip()

def handle_response(response: str):
    try:
        # 1. Tenta encontrar e carregar o JSON vindo do Llama
        json_part = response[response.rfind("{"):]
        data = json.loads(json_part)

        if data.get("tool") == "weather_get_forecast":
            # 2. Busca o clima na API usando a cidade que o Llama identificou
            weather = weather_get_forecast(data["city"])
            
            # 3. PEGA A CURIOSIDADE QUE O LLAMA GEROU (está em 'data', não em 'weather')
            curiosity = data.get("curiosity", "Uma cidade incrível para visitar!")
            
            # 4. Formata a resposta final unindo os dois mundos
            return (f"{weather['temp']:.1f}°C em {weather['city']} ({weather['description'].capitalize()}) - Curiosidade: {curiosity}")
    except Exception as e:
        # Se não for JSON ou der erro, retorna a resposta pura da IA
        pass

    return response

if __name__ == "__main__":
    print("Destin.IA está ativado! Qual cidade você tem curiosidade? Digite 'sair' caso tenha finalizado.\n")

    while True:
        pergunta = input("> ")
        if pergunta.lower() in ["sair", "exit", "quit"]:
            break

        resposta = ask_llama(pergunta)
        print(handle_response(resposta))
