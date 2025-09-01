import os
import google.generativeai as genai
from dotenv import load_dotenv

#key config
load_dotenv()
google_api_key = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=google_api_key)

modelos_disponiveis = {
    '1' : 'gemini-2.5-pro',
    '2' : 'gemini-2.5-flash'
}

print("Escolha o modelo que deseja usar: ")
print("1 - Gemini 2.5 Pro: ")
print("2 - Gemini 2.5 Flash: ")

escolha = ''

while escolha not in modelos_disponiveis:
    escolha = input("Digite 1 ou 2: ")
    if escolha not in modelos_disponiveis:
        print("Opção inválida. Por favor, digite 1 ou 2")

nome_do_modelo = modelos_disponiveis.get(escolha, "gemini-2.5-flash")
print(f"Voce escolheu o modelo: {nome_do_modelo}")

model = genai.GenerativeModel(nome_do_modelo)

chat = model.start_chat(history=[])

print("Olá! Eu sou um chatbot. Digite 'fim' a qualquer momento para sair.")

prompt = input("Esperando Prompt: ")

while prompt.lower() != "fim":
    if prompt.strip():
        try:
            response = chat.send_message(prompt)
            print(response.text)
        except Exception as e:
            print("Ocorreu um erro: {e}")
    else:
        print("Por favor, digite algo para conversarmos.")
         
    prompt = input("Você: ")