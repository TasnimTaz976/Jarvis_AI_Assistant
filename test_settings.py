# 🧪 Test PC Settings Commands

"""
Quick test file to test PC settings voice commands
"""

import speech_recognition as sr
import pyttsx3
import os

def test_settings():
    """Test settings commands"""
    
    print("\n" + "="*60)
    print("🖥️  PC SETTINGS COMMANDS TEST")
    print("="*60)
    
    # Initialize TTS
    engine = pyttsx3.init()
    engine.setProperty('rate', 175)
    engine.setProperty('volume', 0.9)
    
    # Test commands
    test_commands = [
        # Basic settings
        ("settings", "ms-settings:"),
        ("display", "ms-settings:display"),
        ("sound", "ms-settings:sound"),
        ("wifi", "ms-settings:network-wifi"),
        ("bluetooth", "ms-settings:bluetooth"),
        
        # System tools
        ("task manager", "taskmgr"),
        ("device manager", "devmgmt.msc"),
        ("control panel", "control"),
        
        # Advanced
        ("disk cleanup", "cleanmgr"),
        ("system information", "msinfo32"),
    ]
    
    print("\n📋 Available Test Commands:")
    print("-" * 60)
    for i, (cmd, _) in enumerate(test_commands, 1):
        print(f"{i}. open {cmd}")
    
    print("\n" + "="*60)
    print("Type a command to test, or 'quit' to exit")
    print("Example: open wifi")
    print("="*60)
    
    while True:
        try:
            user_input = input("\n💬 You: ").strip().lower()
            
            if user_input in ['quit', 'exit', 'q']:
                print("\n👋 Goodbye!")
                break
            
            if not user_input:
                continue
            
            # Remove "open" from the beginning
            command = user_input.replace("open", "").strip()
            
            # Find matching command
            found = False
            for test_cmd, action in test_commands:
                if test_cmd in command:
                    print(f"\n✅ Opening {test_cmd}...")
                    engine.say(f"Opening {test_cmd}")
                    engine.runAndWait()
                    
                    os.system(f"start {action}")
                    found = True
                    break
            
            if not found:
                print(f"❌ Command '{command}' not found in test list")
                print("Try one of the commands from the list above")
        
        except KeyboardInterrupt:
            print("\n\n👋 Test interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")
    
    print("\n✨ Test completed!")

def test_voice_settings():
    """Test with voice input"""
    
    print("\n" + "="*60)
    print("🎤  VOICE SETTINGS COMMANDS TEST")
    print("="*60)
    
    # Initialize
    listener = sr.Recognizer()
    engine = pyttsx3.init()
    engine.setProperty('rate', 175)
    engine.setProperty('volume', 0.9)
    
    settings_map = {
        "settings": "ms-settings:",
        "display": "ms-settings:display",
        "sound": "ms-settings:sound",
        "bluetooth": "ms-settings:bluetooth",
        "wifi": "ms-settings:network-wifi",
        "network": "ms-settings:network",
        "task manager": "taskmgr",
        "device manager": "devmgmt.msc",
        "control panel": "control",
    }
    
    print("\n📢 Say any of these commands:")
    for cmd in settings_map.keys():
        print(f"   • open {cmd}")
    
    print("\n🎤 Listening for 'open [setting]' commands...")
    print("Press Ctrl+C to stop\n")
    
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
                    print(f"🇧🇩 Heard (Bangla): {command}")
                except:
                    try:
                        command = listener.recognize_google(voice, language="en-US")
                        print(f"🇺🇸 Heard (English): {command}")
                    except:
                        print("❌ Could not understand")
                        continue
                
                if not command:
                    continue
                
                command = command.lower()
                
                # Bengali translations
                bangla_words = {
                    "সেটিংস": "settings",
                    "ডিসপ্লে": "display",
                    "সাউন্ড": "sound",
                    "ব্লুটুথ": "bluetooth",
                    "ওয়াইফাই": "wifi",
                    "নেটওয়ার্ক": "network",
                    "খোলো": "open",
                    "খোল": "open",
                }
                
                for bn, en in bangla_words.items():
                    command = command.replace(bn, en)
                
                # Check if any setting matches
                found = False
                for setting, action in settings_map.items():
                    if setting in command:
                        print(f"✅ Opening {setting}...")
                        engine.say(f"Opening {setting}")
                        engine.runAndWait()
                        
                        os.system(f"start {action}")
                        found = True
                        break
                
                if not found:
                    print("❌ No matching setting found")
                
        except KeyboardInterrupt:
            print("\n\n👋 Voice test stopped. Goodbye!")
            break
        except sr.WaitTimeoutError:
            print("⏱️  Timeout - no speech detected")
        except Exception as e:
            print(f"❌ Error: {e}")
    
    print("\n✨ Voice test completed!")

def main():
    """Main menu"""
    print("\n" + "="*60)
    print("🖥️  PC SETTINGS COMMANDS TESTER")
    print("="*60)
    print("\nChoose test mode:")
    print("1. Text Input Test (type commands)")
    print("2. Voice Input Test (speak commands)")
    print("3. Quit")
    
    choice = input("\nEnter your choice (1-3): ").strip()
    
    if choice == '1':
        test_settings()
    elif choice == '2':
        test_voice_settings()
    elif choice == '3':
        print("\n👋 Goodbye!")
    else:
        print("\n❌ Invalid choice!")

if __name__ == "__main__":
    main()
