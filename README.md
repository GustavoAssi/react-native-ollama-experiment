# React Native + Ollama Experiment

Este projeto é um experimento que conecta um aplicativo mobile em React Native com um backend que realiza chamadas para um modelo local utilizando Ollama.

O objetivo é explorar a integração entre aplicações mobile e modelos de linguagem rodando localmente.

## Estrutura do Projeto

```
react_native_with_ollama_experiment/
│
├── mobile_app/     # Aplicação React Native
└── backend/        # API que se comunica com o Ollama
```

---

# Pré-requisitos

Antes de executar o projeto, certifique-se de ter instalado:

* Python 3.10+
* Node.js
* npm
* Ollama
* Expo CLI (para rodar o app mobile)

---

# Instalação

## 1. Clonar o repositório

```bash
git clone https://github.com/SEU_USUARIO/react-native-ollama-experiment.git
cd react-native-ollama-experiment
```

---

# Backend

## Instalar dependências

```bash
cd backend
pip install -r requirements.txt
```

## Executar a API

```bash
python app.py
```

A API deve iniciar em:

```
http://localhost:8000
```

---

# Ollama

Certifique-se de que o Ollama está instalado e rodando.

Exemplo de execução de um modelo:

```bash
ollama run llama3
```

---

# Mobile App

Em outro terminal:

```bash
cd mobile_app
npm install
```

## Executar o aplicativo

```bash
npx expo start
```

Depois:

* abra o **Expo Go** no celular
* escaneie o QR code

---

# Testando o experimento

1. Inicie o backend
2. Certifique-se de que o Ollama está rodando
3. Inicie o app mobile
4. Envie uma mensagem pelo app
5. O backend irá encaminhar a requisição para o Ollama e retornar a resposta

---

# Objetivo do projeto

Este projeto foi criado para experimentar:

* Integração entre React Native e APIs locais
* Uso de modelos LLM rodando localmente
* Comunicação entre frontend mobile e backend Python
* Exploração de aplicações mobile com IA local
