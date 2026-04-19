import os
import pygame
import time
import speech_recognition as sr
from groq import Groq
from gtts import gTTS
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from dotenv import load_dotenv

# Load credentials
load_dotenv()

app = FastAPI()

# 1. Setup Groq Client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Initialize Pygame Mixer for background audio
pygame.mixer.init()
recognizer = sr.Recognizer()

class Transaction(BaseModel):
    amount: float
    transactionType: str
    timeStamp: str

class ChatRequest(BaseModel):
    transactions: List[Transaction]

def listen_to_user():
    """Captures voice and converts to text."""
    with sr.Microphone() as source:
        print("\n>>> I'm listening... Ask about your transactions.")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=5)
            text = recognizer.recognize_google(audio)
            print(f">>> You said: {text}")
            return text
        except Exception as e:
            print(f">>> System: Didn't catch that.")
            return None

@app.post("/api/ai/voice-chat")
async def voice_chat_loop(request: ChatRequest):
    # Step 1: Voice Input
    user_text = listen_to_user()
    if not user_text:
        return {"error": "No voice detected. Please try again."}

    # Step 2: Prepare Banking Context
    history = "\n".join([
        f"{t.transactionType}: ${t.amount} at {t.timeStamp}" 
        for t in request.transactions
    ])
    
    # Step 3: Generate AI Response using Groq (UPDATED MODEL)
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a helpful banking assistant. "
                        "STRICT INSTRUCTIONS: "
                        "1. Mention the date and time ONLY in Hours and Minutes (AM/PM). "
                        "2. Do not say seconds, milliseconds, or the 'Z' timezone. "
                        "3. Keep the answer very brief (under 20 words) for natural speech."
                    )
                },
                {
                    "role": "user",
                    "content": f"Here is the user's history:\n{history}\n\nUser asked: '{user_text}'"
                }
            ],
            model="llama-3.1-8b-instant", # <--- THE FIX IS HERE
            temperature=0.3,
        )

        ai_answer = chat_completion.choices[0].message.content
        print(f">>> AI Answer: {ai_answer}")

        # Step 4: Text-to-Speech (TTS)
        tts = gTTS(text=ai_answer, lang='en')
        audio_file = "response.mp3"
        
        # Clean up old file if it exists
        if os.path.exists(audio_file):
            try:
                pygame.mixer.music.unload() 
                os.remove(audio_file)
            except: pass
            
        tts.save(audio_file)
        
        # Step 5: Play Audio in Background
        pygame.mixer.music.load(audio_file)
        pygame.mixer.music.set_volume(1.0)
        pygame.mixer.music.play()
        
        # Keep the process alive while audio plays
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
            
        pygame.mixer.music.unload() 

        return {
            "status": "success",
            "question": user_text, 
            "answer": ai_answer
        }

    except Exception as e:
        print(f"ERROR: {str(e)}")
        return {"error": str(e), "answer": "I encountered an error connecting to the AI."}

if __name__ == "__main__":
    import uvicorn
   
    uvicorn.run(app, host="0.0.0.0", port=8000)