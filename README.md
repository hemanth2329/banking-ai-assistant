# 🚀 AI Banking Assistant (Voice Enabled)

An intelligent, voice-powered banking assistant that allows users to query their transaction history using natural language.

👉 Ask questions like:  
🎤 *"What was my latest transaction?"*  
…and get instant AI-powered responses in both **text and voice**.

---

## 🔥 Key Features

- 🎤 Voice Input (Speech Recognition)  
- 🤖 AI-Powered Responses (Groq LLM)  
- ⚡ Ultra-Fast Inference using Groq  
- 🔊 Voice Output (Text-to-Speech)  
- 📊 Transaction-Based Query System  
- 🔗 Integrated with Spring Boot Backend  

---

## 🛠️ Tech Stack

| Layer        | Technology |
|-------------|-----------|
| Backend API | Spring Boot (Java) |
| Database    | MySQL |
| AI Service  | FastAPI (Python) |
| LLM         | Groq API |
| Voice Input | SpeechRecognition |
| Voice Output| gTTS |

---

## ⚡ Architecture

User Voice  
   ↓  
Speech-to-Text  
   ↓  
FastAPI (AI Service)  
   ↓  
Groq LLM (Processing)  
   ↓  
Response (Text)  
   ↓  
Text-to-Speech  
   ↓  
User Audio Output  

---
## 🚀 How to Run

### 1. Clone Repository
```bash
git clone https://github.com/your-username/ai-banking-assistant.git
cd ai-banking-assistant
pip install -r requirements.txt

