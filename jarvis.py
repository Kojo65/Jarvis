"""
JARVIS AI Voice Assistant
A voice-based AI assistant that listens, thinks, and responds with voice and text. Inspired by Iron Man's AI.
Features:
- Voice recognition using SpeechRecognition
"""

import os
import sys
import pyttsx3
import speech_recognition as sr
from datetime import datetime
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class JarvisAI:
    """JARVIS AI Assistant with voice capabilities"""
    
    def __init__(self):
        """Initialize JARVIS with speech recognition and text-to-speech"""
        # Initialize text-to-speech engine
        self.engine = pyttsx3.init()
        self._setup_voice()
        
        # Initialize speech recognizer
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = 4000
        
        # API configuration
        self.api_key = os.getenv("OPENAI_API_KEY") or os.getenv("GROQ_API_KEY")
        self.use_openai = os.getenv("USE_OPENAI", "true").lower() == "true"
        self.model = os.getenv("AI_MODEL", "gpt-3.5-turbo")
        
        # Greeting flag
        self.initialized = False

    def _setup_voice(self):
        """Configure voice engine for Windows, select default voice"""
        voices = self.engine.getProperty('voices')
        if voices:
            # Set the first available voice (usually Microsoft David or Zira)
            self.engine.setProperty('voice', voices[0].id)
        self.engine.setProperty('rate', 150)   # Speed of speech
        self.engine.setProperty('volume', 1.0) # Max volume
        
        # Quick test to confirm TTS is working
        self.engine.say("Testing JARVIS voice. Systems online.")
        self.engine.runAndWait()
    
    def speak(self, text):
        """Convert text to speech and play it"""
        print(f"JARVIS: {text}")
        self.engine.say(text)
        self.engine.runAndWait()
    
    def listen(self):
        """Listen for voice input from the user"""
        try:
            with sr.Microphone() as source:
                print("\nListening...", end=" ")
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = self.recognizer.listen(source, timeout=5)
            
            print("Processing...")
            text = self.recognizer.recognize_google(audio)
            print(f"You: {text}")
            return text
            
        except sr.UnknownValueError:
            self.speak("Sorry, I couldn't understand that. Could you repeat?")
            return None
        except sr.RequestError as e:
            error_msg = f"Error with the speech recognition service: {e}"
            self.speak("I'm having trouble with the speech service.")
            return None
        except sr.Timeout:
            self.speak("I didn't hear anything. Please try again.")
            return None
    
    def get_ai_response(self, user_input):
        """Get response from AI API"""
        if not self.api_key:
            return self._get_local_response(user_input)
        
        try:
            if self.use_openai or "openai" in self.api_key.lower():
                return self._get_openai_response(user_input)
            else:
                return self._get_groq_response(user_input)
        except Exception as e:
            print(f"API Error: {e}")
            return self._get_local_response(user_input)
    
    def _get_openai_response(self, user_input):
        """Get response from OpenAI API"""
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            payload = {
                "model": self.model,
                "messages": [
                    {
                        "role": "system",
                        "content": "You are JARVIS, an intelligent AI assistant inspired by Iron Man's AI. You are helpful, witty, and professional. Keep responses concise and under 2 sentences for voice delivery."
                    },
                    {
                        "role": "user",
                        "content": user_input
                    }
                ],
                "temperature": 0.7,
                "max_tokens": 150
            }
            
            response = requests.post(
                "https://api.openai.com/v1/chat/completions",
                headers=headers,
                json=payload,
                timeout=10
            )
            
            if response.status_code == 200:
                return response.json()["choices"][0]["message"]["content"]
            else:
                print(f"OpenAI API Error: {response.status_code}")
                return self._get_local_response(user_input)
                
        except Exception as e:
            print(f"OpenAI Error: {e}")
            return self._get_local_response(user_input)
    
    def _get_groq_response(self, user_input):
        """Get response from Groq API (free tier available)"""
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            payload = {
                "model": "mixtral-8x7b-32768",
                "messages": [
                    {
                        "role": "system",
                        "content": "You are JARVIS, an intelligent AI assistant inspired by Iron Man's AI. You are helpful, witty, and professional. Keep responses concise and under 2 sentences for voice delivery."
                    },
                    {
                        "role": "user",
                        "content": user_input
                    }
                ],
                "temperature": 0.7,
                "max_tokens": 150
            }
            
            response = requests.post(
                "https://api.groq.com/openai/v1/chat/completions",
                headers=headers,
                json=payload,
                timeout=10
            )
            
            if response.status_code == 200:
                return response.json()["choices"][0]["message"]["content"]
            else:
                return self._get_local_response(user_input)
                
        except Exception as e:
            print(f"Groq Error: {e}")
            return self._get_local_response(user_input)
    
    def _get_local_response(self, user_input):
        """Provide a local response without API (fallback)"""
        user_input_lower = user_input.lower()
        
        responses = {
            "hello": "Hello sir. How can I be of service?",
            "hi": "Good day. What can I do for you?",
            "how are you": "I'm functioning at optimal capacity. Thank you for asking.",
            "what is your name": "I am JARVIS, your personal AI assistant.",
            "what time is it": f"The time is {datetime.now().strftime('%I:%M %p')}.",
            "what is the date": f"Today is {datetime.now().strftime('%A, %B %d, %Y')}.",
            "goodbye": "Goodbye sir. It was a pleasure assisting you.",
            "bye": "Farewell. See you soon.",
            "help": "I can answer questions, get information, and assist with various tasks. Just ask!",
        }
        
        for key, response in responses.items():
            if key in user_input_lower:
                return response
        
        return "I'm not quite sure how to respond to that, but I'll do my best. Could you rephrase your question?"
    
    def initialize(self):
        """Initialize JARVIS with startup sequence"""
        self.speak("Good day. JARVIS online. Systems nominal. Ready to serve.")
        self.initialized = True
    
    def run(self):
        """Main loop for JARVIS"""
        if not self.initialized:
            self.initialize()
        
        print("\n" + "="*50)
        print("JARVIS AI VOICE ASSISTANT")
        print("="*50)
        print("Say 'exit' or 'goodbye' to quit")
        print("="*50 + "\n")
        
        while True:
            try:
                # Listen for user input
                user_input = self.listen()
                
                if user_input is None:
                    continue
                
                # Check for exit commands
                if any(word in user_input.lower() for word in ["exit", "quit", "goodbye", "bye"]):
                    self.speak("Thank you for your time. Shutting down. Farewell.")
                    break
                
                # Get AI response
                response = self.get_ai_response(user_input)
                
                # Speak the response
                self.speak(response)
                
            except KeyboardInterrupt:
                print("\n\nShutting down...")
                self.speak("Shutting down. Goodbye.")
                break
            except Exception as e:
                print(f"Error: {e}")
                self.speak("An error occurred. Please try again.")


def main():
    """Main entry point"""
    jarvis = JarvisAI()
    jarvis.run()


if __name__ == "__main__":
    main()
