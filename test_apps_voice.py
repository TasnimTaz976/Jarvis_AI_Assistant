# Quick voice test for apps command

import speech_recognition as sr
import pyttsx3
import os

def test_apps_voice():
    """Test apps command with voice"""
    
    print("\n" + "="*60)
    print("🎤 Apps Command Voice Test")
    print("="*60)
    
    listener = sr.Recognizer()
    engine = pyttsx3.init()
    engine.setProperty('rate', 175)
    engine.setProperty('volume', 0.9)
    
    print("\n📢 Try saying:")
    print("   • 'apps'")
    print("   • 'apps e dhukho'")
    print("   • 'অ্যাপস ঢুকো'")
    print("   • 'open apps'")
    print("\nPress Ctrl+C to stop\n")
    
    while True:
        try:
            with sr.Microphone() as source:
                print("🎤 Listening...")
                listener.adjust_for_ambient_noise(source, duration=0.5)
                voice = listener.listen(source, timeout=5, phrase_time_limit=8)
                
                print("🔄 Processing...")
                
                # Try both languages
                command = None
                try:
                    command = listener.recognize_google(voice, language="bn-BD")
                    print(f"🇧🇩 Heard: {command}")
                except:
                    try:
                        command = listener.recognize_google(voice, language="en-US")
                        print(f"🇺🇸 Heard: {command}")
                    except:
                        print("❌ Could not understand")
                        continue
                
                if not command:
                    continue
                
                command = command.lower()
                
                # Bengali translations (same as jarvis.py)
                bangla_words = {
                    "খোলো": "open",
                    "ঢুকো": "open",
                    "ঢোকো": "open",
                    "দেখো": "open",
                    "অ্যাপস": "apps",
                    "অ্যাপ": "app",
                    "এ": "",
                    "ই": "",
                }
                
                for bn, en in bangla_words.items():
                    command = command.replace(bn, en)
                
                command = " ".join(command.split())
                
                print(f"✨ Cleaned: '{command}'")
                
                # Check if apps matches
                if "apps" in command:
                    print("✅ SUCCESS! Opening Apps settings...")
                    engine.say("Opening Apps settings")
                    engine.runAndWait()
                    os.system("start ms-settings:appsfeatures")
                else:
                    print("❌ 'apps' not found in command")
                
        except KeyboardInterrupt:
            print("\n\n👋 Test stopped!")
            break
        except sr.WaitTimeoutError:
            print("⏱️  Timeout - no speech detected")
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_apps_voice()
