# Destin.IA 🌍

Agente local que integra um modelo LLM self-hosted (Qwen3 via Ollama) com APIs de clima em tempo real e insights turísticos. O projeto utiliza uma lógica de orquestração em Python para garantir que a IA decida quando buscar dados externos, evitando alucinações e entregando respostas precisas.

## ✨ Funcionalidades

**Clima em Tempo Real:** Consulta dados meteorológicos de qualquer cidade via OpenWeather API.

**Curiosidades Culturais:** O modelo gera insights curtos sobre o destino consultado.

**Saída Estruturada:** Uso de System Prompt rígido para garantir respostas em JSON, facilitando a integração com o código Python.

**Privacidade e Custo Zero:** Processamento de linguagem natural feito 100% localmente através do Ollama.

## 🚀 Como Rodar

### 1. Preparar o ambiente
Recomenda-se o uso de um ambiente virtual para manter as dependências isoladas:
```bash
# Criar o virtualenv e ativar (Mac/Linux)
python3 -m venv .venv
source .venv/bin/activate