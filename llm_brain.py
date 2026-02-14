"""
Jarvis AI Brain - Local LLM Integration
Uses Ollama to run local language models for natural language understanding
"""

import requests
import json
from typing import Optional, Dict, List

class LLMBrain:
    """Local LLM integration for natural language understanding"""
    
    def __init__(self, model_name: str = "llama3.2", base_url: str = "http://localhost:11434"):
        """
        Initialize LLM Brain
        
        Args:
            model_name: Ollama model to use (default: llama3.2 - 3B model, fast & good)
            base_url: Ollama API endpoint
        """
        self.model_name = model_name
        self.base_url = base_url
        self.api_endpoint = f"{base_url}/api/generate"
        self.chat_endpoint = f"{base_url}/api/chat"
        self.available = False
        self.conversation_history = []
        
        # Check if Ollama is running
        self.check_availability()
        
        # System prompt for Jarvis
        self.system_prompt = """You are Jarvis, a personal AI assistant. You help users with:
1. Answering questions
2. Detecting commands (open apps, search web, system control)
3. Having casual conversations in English and Bangla

When user asks to do something, detect the intent and respond with action in this format:
ACTION: <command_type>
DETAILS: <specific details>

Command types: OPEN_APP, OPEN_WEBSITE, SEARCH_WEB, SYSTEM_CONTROL, ANSWER_QUESTION, CASUAL_CHAT

For casual conversation, just respond naturally without ACTION format.
Keep responses short and helpful."""
    
    def check_availability(self) -> bool:
        """Check if Ollama is running and model is available"""
        try:
            # Check if Ollama server is running
            response = requests.get(f"{self.base_url}/api/tags", timeout=2)
            if response.status_code == 200:
                models = response.json().get('models', [])
                model_names = [m['name'] for m in models]
                
                # Check if our model is available
                if any(self.model_name in name for name in model_names):
                    self.available = True
                    print(f"✅ LLM Brain active: {self.model_name}")
                    return True
                else:
                    print(f"⚠️  Model '{self.model_name}' not found. Available models: {model_names}")
                    print(f"   Run: ollama pull {self.model_name}")
                    return False
        except requests.exceptions.RequestException as e:
            print(f"⚠️  Ollama not running. Start it with: ollama serve")
            return False
        
        return False
    
    def generate(self, prompt: str, use_history: bool = False) -> Optional[str]:
        """
        Generate response from LLM
        
        Args:
            prompt: User input/question
            use_history: Whether to use conversation history
            
        Returns:
            Generated response or None if error
        """
        if not self.available:
            return None
        
        try:
            if use_history:
                # Use chat endpoint with history
                messages = [{"role": "system", "content": self.system_prompt}]
                messages.extend(self.conversation_history)
                messages.append({"role": "user", "content": prompt})
                
                payload = {
                    "model": self.model_name,
                    "messages": messages,
                    "stream": False
                }
                
                response = requests.post(
                    self.chat_endpoint,
                    json=payload,
                    timeout=30
                )
            else:
                # Simple generation without history
                full_prompt = f"{self.system_prompt}\n\nUser: {prompt}\nJarvis:"
                
                payload = {
                    "model": self.model_name,
                    "prompt": full_prompt,
                    "stream": False
                }
                
                response = requests.post(
                    self.api_endpoint,
                    json=payload,
                    timeout=30
                )
            
            if response.status_code == 200:
                result = response.json()
                
                if use_history:
                    answer = result.get('message', {}).get('content', '')
                    # Update conversation history
                    self.conversation_history.append({"role": "user", "content": prompt})
                    self.conversation_history.append({"role": "assistant", "content": answer})
                    
                    # Keep only last 10 messages (5 exchanges)
                    if len(self.conversation_history) > 10:
                        self.conversation_history = self.conversation_history[-10:]
                else:
                    answer = result.get('response', '')
                
                return answer.strip()
            else:
                print(f"❌ LLM Error: {response.status_code}")
                return None
                
        except requests.exceptions.Timeout:
            print("⏱️  LLM timeout - model might be too slow")
            return None
        except Exception as e:
            print(f"❌ LLM Error: {e}")
            return None
    
    def detect_command(self, text: str) -> Dict[str, str]:
        """
        Use LLM to detect command intent from natural language
        
        Args:
            text: User's natural language input
            
        Returns:
            Dictionary with 'type' and 'details' of command
        """
        if not self.available:
            return {"type": "NONE", "details": ""}
        
        prompt = f"""Analyze this command and extract the action:
"{text}"

Respond ONLY in this format:
TYPE: <one of: OPEN_APP, OPEN_WEBSITE, SEARCH_WEB, SYSTEM_CONTROL, CASUAL_CHAT, QUESTION>
TARGET: <specific app/website/search term/etc>

Examples:
"open chrome" -> TYPE: OPEN_APP, TARGET: chrome
"search for python tutorials" -> TYPE: SEARCH_WEB, TARGET: python tutorials  
"what's the weather" -> TYPE: QUESTION, TARGET: weather"""
        
        response = self.generate(prompt, use_history=False)
        
        if response:
            # Parse response
            command_type = "NONE"
            details = ""
            
            for line in response.split('\n'):
                if line.startswith('TYPE:'):
                    command_type = line.replace('TYPE:', '').strip()
                elif line.startswith('TARGET:'):
                    details = line.replace('TARGET:', '').strip()
            
            return {"type": command_type, "details": details}
        
        return {"type": "NONE", "details": ""}
    
    def answer_question(self, question: str) -> Optional[str]:
        """
        Answer a general question using LLM
        
        Args:
            question: User's question
            
        Returns:
            Answer or None
        """
        if not self.available:
            return None
        
        prompt = f"""Answer this question briefly and helpfully:
{question}

Keep the answer short (2-3 sentences). If you don't know, say so."""
        
        return self.generate(prompt, use_history=True)
    
    def chat(self, message: str) -> Optional[str]:
        """
        Have a casual conversation
        
        Args:
            message: User's message
            
        Returns:
            Response or None
        """
        if not self.available:
            return None
        
        return self.generate(message, use_history=True)
    
    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []
        print("🧠 Conversation history cleared")


# Test function
def test_llm():
    """Test LLM brain functionality"""
    print("🧪 Testing LLM Brain...\n")
    
    brain = LLMBrain()
    
    if not brain.available:
        print("\n❌ LLM not available. Make sure:")
        print("1. Ollama is installed: https://ollama.ai")
        print("2. Ollama is running: ollama serve")
        print("3. Model is pulled: ollama pull llama3.2")
        return
    
    # Test 1: Simple question
    print("\n📝 Test 1: Simple Question")
    print("Q: What is Python?")
    answer = brain.answer_question("What is Python?")
    print(f"A: {answer}\n")
    
    # Test 2: Command detection
    print("\n📝 Test 2: Command Detection")
    test_commands = [
        "open google chrome",
        "search for machine learning tutorials",
        "what's the weather today"
    ]
    
    for cmd in test_commands:
        print(f"Input: '{cmd}'")
        result = brain.detect_command(cmd)
        print(f"Result: {result}\n")
    
    # Test 3: Casual chat
    print("\n📝 Test 3: Casual Chat")
    print("User: Hello, how are you?")
    response = brain.chat("Hello, how are you?")
    print(f"Jarvis: {response}\n")
    
    print("✅ Testing complete!")


if __name__ == "__main__":
    test_llm()
