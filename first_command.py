"""
First Voice Command Script
Basic voice-controlled assistant that can execute simple commands
"""

import speech_recognition as sr
import pyttsx3
import os
import webbrowser

# Initialize components
listener = sr.Recognizer()
engine = pyttsx3.init()

# Configure TTS
engine.setProperty('rate', 175)
engine.setProperty('volume', 0.9)

def speak(text):
    """Convert text to speech"""
    print(f"🤖 Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()

def listen_command():
    """Listen to user's voice command"""
    try:
        with sr.Microphone() as source:
            print("\n🎤 Listening...")
            listener.adjust_for_ambient_noise(source, duration=0.5)
            voice = listener.listen(source, timeout=5, phrase_time_limit=5)
            
            print("🔄 Processing...")
            command = listener.recognize_google(voice)
            command = command.lower()
            
            print(f"👤 You: {command}")
            return command
            
    except sr.WaitTimeoutError:
        speak("I didn't hear anything. Please try again.")
        return ""
    except sr.UnknownValueError:
        speak("Sorry, I couldn't understand that.")
        return ""
    except Exception as e:
        print(f"Error: {e}")
        return ""

def execute_command(command):
    """Execute the voice command"""
    
    if not command:
        return
    
    # Open Chrome
    if "open chrome" in command or "chrome" in command:
        speak("Opening Google Chrome")
        os.system("start chrome")
    
    # Open VS Code
    elif "open vs code" in command or "open visual studio code" in command or "vs code" in command:
        speak("Opening Visual Studio Code")
        os.system("code")
    
    # Open Notepad
    elif "open notepad" in command or "notepad" in command:
        speak("Opening Notepad")
        os.system("notepad")
    
    # Open File Explorer
    elif "open file explorer" in command or "open explorer" in command:
        speak("Opening File Explorer")
        os.system("explorer")
    
    # Search on Google
    elif "search" in command or "google" in command:
        speak("What do you want to search?")
        search_query = listen_command()
        if search_query:
            speak(f"Searching for {search_query}")
            webbrowser.open(f"https://www.google.com/search?q={search_query}")
    
    # Open YouTube
    elif "youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
    
    # Exit command
    elif "exit" in command or "quit" in command or "stop" in command:
        speak("Goodbye! Have a great day!")
        return False
    
    # Unknown command
    else:
        speak("I'm not sure how to do that yet.")
    
    return True

def main():
    """Main function"""
    print("="*60)
    print(" "*15 + "🤖 JARVIS ASSISTANT 🤖")
    print("="*60)
    
    speak("Hello! I am your personal assistant. How can I help you?")
    
    while True:
        command = listen_command()
        
        if not execute_command(command):
            break
        
        print("\n" + "-"*60)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user.")
        speak("Shutting down. Goodbye!")
