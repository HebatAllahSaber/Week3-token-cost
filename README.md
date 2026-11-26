# Week 3 – Chat Completion API with Token & Cost Analysis

A Python script that sends questions to the OpenAI Chat Completions API,
prints each answer, and calculates the tokens and cost of every request.

- Endpoint: `POST https://api.openai.com/v1/chat/completions`
- Model: `gpt-6-luna`
- Price (per 1M tokens): $0.10 input, $0.50 output

## How the cost is calculated
```
cost = (input_tokens × input_price + output_tokens × output_price) / 1,000,000
```
The token numbers come from the `usage` part of the API response.

## Setup
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```
Copy `.env.example` to `.env` and put your API key in it.

## Run
```
python chat_cost.py
```
