"""
Text-to-Speech Test Script
Test if TTS (Text-to-Speech) engine is working properly
"""

import pyttsx3

def test_tts():
    """Test text-to-speech functionality"""
    print("="*50)
    print("Text-to-Speech Test")
    print("="*50)
    
    try:
        # Initialize TTS engine
        engine = pyttsx3.init()
        
        # Get available voices
        voices = engine.getProperty('voices')
        
        print(f"\n✅ TTS Engine initialized successfully!")
        print(f"📢 Available voices: {len(voices)}")
        
        # Set properties
        engine.setProperty('rate', 175)     # Speed of speech
        engine.setProperty('volume', 0.9)   # Volume (0.0 to 1.0)
        
        # You can change voice (0 = male, 1 = female typically)
        engine.setProperty('voice', voices[0].id)
        
        # Test message
        test_message = "Hello! I am your personal AI assistant. My voice system is working perfectly."
        
        print(f"\n🔊 Speaking: '{test_message}'")
        
        engine.say(test_message)
        engine.runAndWait()
        
        print("\n✅ Text-to-Speech test successful!")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    test_tts()
