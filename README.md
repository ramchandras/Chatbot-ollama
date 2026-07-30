# 🤖 AI Chatbot using Ollama + LangChain + Streamlit

A simple AI chatbot built using **LangChain**, **Ollama**, **Streamlit**, and **LangSmith**.

The application runs a local LLM (Llama2) through Ollama and provides a clean Streamlit interface for interacting with the model.

---

## 🚀 Features

- Local LLM using Ollama
- Streamlit Web UI
- LangChain LCEL pipeline
- LangSmith tracing
- Prompt Templates
- Output Parsing
- Easy to extend with different models

---

## 🛠 Tech Stack

- Python 3.x
- Streamlit
- LangChain
- Ollama
- LangSmith

---

## 📁 Project Structure

```
chatbot_ollama/
│
├── chatbotollama.py
├── app.py
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
├── pyproject.toml
└── .env (not included)
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/chatbot-ollama.git

cd chatbot-ollama
```

---

### Create Virtual Environment

Windows

```bash
python -m venv .venv
```

Activate

```bash
.venv\Scripts\activate
```

Mac/Linux

```bash
python3 -m venv .venv

source .venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Install Ollama

Download from

https://ollama.com

Pull the model

```bash
ollama pull llama2
```

Start Ollama

```bash
ollama serve
```

---

## Configure Environment Variables

Create a `.env` file.

```env
LANGCHAIN_API_KEY=your_api_key
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=Ollama Chatbot
```

---

## Run the Application

```bash
streamlit run chatbotollama.py
```

The application will open at

```
http://localhost:8501
```

---

## Sample Screenshot

(Add a screenshot here)

---

## Future Improvements

- Chat History
- Multiple Models
- Conversation Memory
- RAG using PDF
- Vector Database Integration
- Agentic AI Support
- Voice Input
- Streaming Responses

---

## License

MIT License

---

## Author

Ramchandra Sharma

GitHub:
https://github.com/ramchandras

LinkedIn:
https://www.linkedin.com/in/ramchandra-sharma-73b7ab177/