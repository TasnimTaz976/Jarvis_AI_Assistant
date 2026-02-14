"""
🚀 QUICK START GUIDE - Jarvis AI Assistant
Run this to get started quickly!
"""

print("="*70)
print(" "*15 + "🤖 JARVIS ASSISTANT - QUICK START 🤖")
print("="*70)

print("\n✅ All required files have been created!")
print("\n🌐 Language Support: English + বাংলা (Bangla)")
print("\n📋 Project Structure:")
print("   ├── mic_test.py           # Test your microphone")
print("   ├── tts_test.py           # Test text-to-speech")
print("   ├── first_command.py      # Basic voice commands")
print("   ├── jarvis.py             # Full-featured assistant")
print("   ├── config.py             # Configuration settings")
print("   └── requirements.txt      # Dependencies")

print("\n" + "="*70)
print("🎯 STEP-BY-STEP TESTING")
print("="*70)

print("\n📍 Step 1: Test Microphone")
print("   Command: python mic_test.py")
print("   Expected: You speak → System recognizes your speech")

print("\n📍 Step 2: Test Text-to-Speech")
print("   Command: python tts_test.py")
print("   Expected: System speaks to you")

print("\n📍 Step 3: Try Basic Commands")
print("   Command: python first_command.py")
print("   Expected: Say 'Open Chrome' and Chrome opens")

print("\n📍 Step 4: Run Full Jarvis")
print("   Command: python jarvis.py")
print("   Expected: Full-featured AI assistant!")

print("\n" + "="*70)
print("🎤 SAMPLE COMMANDS TO TRY")
print("="*70)

sample_commands = [
    "What's the time?",
    "What's the date?",
    "Open Chrome",
    "Open VS Code",
    "Search for Python tutorials",
    "Open YouTube",
    "Take screenshot",
    "Create folder named test",
    "Exit"
]

print("\n📍 English Commands:")
for i, cmd in enumerate(sample_commands, 1):
    print(f"   {i}. \"{cmd}\"")

bangla_commands = [
    "সময় কত?",
    "ডি ড্রাইভ খোলো",
    "ক্রোম খোলো",
    "ডাউনলোড ফোল্ডার খোলো",
    "কেমন আছো?",
    "বিদায়"
]

print("\n📍 বাংলা Commands:")
for i, cmd in enumerate(bangla_commands, 1):
    print(f"   {i}. \"{cmd}\"")

print("\n" + "="*70)
print("⚠️  IMPORTANT NOTES")
print("="*70)

print("\n   1. Make sure your microphone is connected and working")
print("   2. Ensure you have internet connection (for speech recognition)")
print("   3. Speak clearly and not too fast")
print("   4. Say 'exit' or 'quit' to stop the assistant")
print("   5. 🇧🇩 You can speak in English OR Bangla - Jarvis understands both!")
print("\n   📖 For Bangla commands, see: BANGLA_COMMANDS.md")

print("\n" + "="*70)
print("🔧 IF SOMETHING DOESN'T WORK")
print("="*70)

print("\n   • Microphone issue? → Check Windows mic permissions")
print("   • Package missing? → pip install -r requirements.txt")
print("   • PyAudio error? → Already installed! (0.2.14)")
print("   • Can't hear assistant? → Check speaker volume")

print("\n" + "="*70)
print("✨ READY TO START!")
print("="*70)

print("\n🎯 Run this command to start:")
print("\n   >>> python jarvis.py")
print("\n" + "="*70 + "\n")

# Ask user if they want to run a test
user_input = input("Would you like to run a quick test? (y/n): ").lower()

if user_input == 'y':
    print("\n🎤 Testing microphone in 3 seconds...")
    print("Say something when you hear 'Listening...'")
    
    import time
    time.sleep(3)
    
    try:
        import speech_recognition as sr
        import pyttsx3
        
        listener = sr.Recognizer()
        engine = pyttsx3.init()
        
        with sr.Microphone() as source:
            print("\n🎤 Listening...")
            listener.adjust_for_ambient_noise(source, duration=1)
            voice = listener.listen(source, timeout=5, phrase_time_limit=5)
            
            print("🔄 Processing...")
            command = listener.recognize_google(voice)
            
            print(f"\n✅ You said: '{command}'")
            
            engine.say(f"You said {command}. System is working perfectly!")
            engine.runAndWait()
            
            print("\n✅ Test successful! Everything is working!")
            
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        print("Please check your microphone and internet connection.")
else:
    print("\n👍 No problem! Run the test files manually when ready.")

print("\n🚀 Happy coding! Enjoy your Jarvis assistant!\n")
