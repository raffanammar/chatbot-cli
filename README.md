# Chatbot CLI

Chatbot berbasis Claude AI yang berjalan di terminal, dibungkus dalam Docker container.

## Fitur

- Percakapan natural dengan Claude AI
- Menyimpan conversation history (ingat konteks)
- Bisa di-reset dengan perintah `clear`
- Berjalan di Docker container

## Cara Pakai

```bash
# Clone repo
git clone git@github.com:raffanammar/chatbot-cli.git
cd chatbot-cli

# Buat file .env
echo "ANTHROPIC_API_KEY=sk-ant-xxxxxx" > .env

# Build image
docker build -t chatbot-cli .

# Jalankan
docker run -it --env-file .env chatbot-cli
```

## Learning Context

Fase 1 Minggu 4 — Capstone project roadmap DevOps + AI/ML Engineering.
