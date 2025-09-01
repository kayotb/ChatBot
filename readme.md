Chatbot com Gemini
Este é um script de chatbot simples e interativo em Python, projetado para se comunicar com os modelos de linguagem do Google, Gemini Pro e Gemini Flash, através da API. Ele permite que o usuário escolha o modelo preferido e mantenha uma conversa contínua diretamente do terminal.

🚀 Funcionalidades
Seleção de Modelo: Opção de escolher entre os modelos Gemini 2.5 Pro e Gemini 2.5 Flash.

Conversa Contínua: Mantém o histórico da conversa, permitindo que o chatbot responda com base em prompts anteriores.

Interface Simples: Utiliza uma interface de linha de comando clara e fácil de usar.

Gerenciamento de Chave API: Usa um arquivo .env para gerenciar a chave da API de forma segura.

💻 Como Usar
Pré-requisitos
Antes de executar o script, certifique-se de ter o Python e as bibliotecas necessárias instaladas.

Instale as bibliotecas:

pip install google-generativeai python-dotenv

Configuração da Chave da API
Para usar a API do Google Gemini, você precisa obter uma chave de API e configurá-la em seu ambiente.

Obtenha sua chave de API:
Vá para Google AI Studio para criar sua chave de API.

Crie um arquivo .env:
No mesmo diretório do seu script Python, crie um arquivo chamado .env.

Adicione sua chave ao arquivo:
Abra o arquivo .env e adicione a seguinte linha, substituindo SUA_CHAVE_DE_API_AQUI pela sua chave:

GOOGLE_API_KEY="SUA_CHAVE_DE_API_AQUI"

Executando o Chatbot
Com a chave de API configurada, você pode executar o script no terminal:

python seu_script.py

O chatbot irá solicitar que você escolha um modelo e, em seguida, você poderá iniciar a conversa. Para sair, basta digitar fim.

🤝 Contribuição
Contribuições são muito bem-vindas! Se você tiver ideias para melhorias, novas funcionalidades ou encontrar algum bug, sinta-se à vontade para abrir uma "issue" ou um "pull request" no GitHub.