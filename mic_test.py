"""
Microphone Test Script
Test if your microphone is working properly with speech recognition
"""

import speech_recognition as sr

def test_microphone():
    """Test microphone input and speech recognition"""
    listener = sr.Recognizer()
    
    print("="*50)
    print("Microphone Test - Say something...")
    print("="*50)
    
    try:
        with sr.Microphone() as source:
            print("\n🎤 Listening... (Speak now)")
            
            # Adjust for ambient noise
            listener.adjust_for_ambient_noise(source, duration=1)
            
            # Listen for audio input
            voice = listener.listen(source, timeout=5, phrase_time_limit=5)
            
            print("🔄 Processing your speech...")
            
            # Convert speech to text using Google Speech Recognition
            command = listener.recognize_google(voice)
            
            print(f"\n✅ You said: '{command}'")
            print("\n✅ Microphone test successful!")
            
    except sr.WaitTimeoutError:
        print("\n❌ No speech detected. Please try again.")
    except sr.UnknownValueError:
        print("\n❌ Could not understand audio. Please speak clearly.")
    except sr.RequestError as e:
        print(f"\n❌ Could not request results; {e}")
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    test_microphone()
