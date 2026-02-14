"""
Jarvis - Advanced Personal AI Assistant
Full-featured voice-controlled PC assistant with AI Brain
"""

import speech_recognition as sr
import pyttsx3
import os
import webbrowser
import datetime
import pyautogui
import subprocess
from pathlib import Path
import time
import random
import json
from config import LANGUAGE, VOICE_RATE, VOICE_VOLUME, VOICE_GENDER, ENABLE_LLM, LLM_MODEL, LLM_URL

# Import AI Brain (Phase 2)
try:
    from llm_brain import LLMBrain
    LLM_AVAILABLE = True
except ImportError:
    LLM_AVAILABLE = False
    print("⚠️  LLM Brain module not found. Running without AI features.")

# Import custom shortcuts if available
try:
    from custom_shortcuts import CUSTOM_SHORTCUTS, CUSTOM_APPS
except ImportError:
    CUSTOM_SHORTCUTS = {}
    CUSTOM_APPS = {}

# Import learned commands
try:
    from learned_commands import LEARNED_COMMANDS, CONVERSATION_RESPONSES
except ImportError:
    LEARNED_COMMANDS = {}
    CONVERSATION_RESPONSES = {}

class JarvisAssistant:
    """Main Jarvis Assistant Class"""
    
    def __init__(self):
        """Initialize Jarvis"""
        # Speech Recognition
        self.listener = sr.Recognizer()
        
        # Text-to-Speech
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', VOICE_RATE)
        self.engine.setProperty('volume', VOICE_VOLUME)
        
        # Get voice (you can change index for different voice)
        voices = self.engine.getProperty('voices')
        self.engine.setProperty('voice', voices[VOICE_GENDER].id)  # 0 = male, 1 = female
        
        # Language settings
        self.language = LANGUAGE
        self.detected_language = "en"  # Track detected language for responses
        
        # Assistant name
        self.name = "Jarvis"
        
        # Store last spoken message for repeat
        self.last_message = ""
        
        # Common folder shortcuts (customize these for your PC)
        self.shortcuts = {
            "downloads": os.path.expanduser("~\\Downloads"),
            "download": os.path.expanduser("~\\Downloads"),
            "documents": os.path.expanduser("~\\Documents"),
            "document": os.path.expanduser("~\\Documents"),
            "desktop": os.path.expanduser("~\\Desktop"),
            "pictures": os.path.expanduser("~\\Pictures"),
            "picture": os.path.expanduser("~\\Pictures"),
            "videos": os.path.expanduser("~\\Videos"),
            "video": os.path.expanduser("~\\Videos"),
            "music": os.path.expanduser("~\\Music"),
        }
        
        # Merge custom shortcuts from custom_shortcuts.py
        if CUSTOM_SHORTCUTS:
            self.shortcuts.update(CUSTOM_SHORTCUTS)
            print(f"📁 Loaded {len(CUSTOM_SHORTCUTS)} custom shortcuts")
        
        # Learning system
        self.learned_commands = LEARNED_COMMANDS.copy()
        self.learned_file = "learned_commands.py"
        
        # Mode settings
        self.silent_mode = False  # Set to True for no voice responses
        self.conversational_mode = True  # Set to True for casual conversation
        
        # AI Brain (Phase 2)
        self.llm_brain = None
        if ENABLE_LLM and LLM_AVAILABLE:
            try:
                self.llm_brain = LLMBrain(model_name=LLM_MODEL, base_url=LLM_URL)
                if not self.llm_brain.available:
                    print("💡 Tip: Install Ollama and run: ollama pull llama3.2")
            except Exception as e:
                print(f"⚠️  Could not initialize LLM Brain: {e}")
                self.llm_brain = None
        
        print(f"✅ {self.name} initialized successfully!")
        if self.learned_commands:
            print(f"🧠 Loaded {len(self.learned_commands)} learned commands")
    
    def speak(self, text, force=False):
        """Convert text to speech"""
        print(f"🤖 {self.name}: {text}")
        self.last_message = text
        
        # Only speak if not in silent mode (or forced)
        if not self.silent_mode or force:
            self.engine.say(text)
            self.engine.runAndWait()
    
    def get_response(self, en_text, bn_text=None):
        """Get response in appropriate language"""
        if self.detected_language == "bn" and bn_text:
            return bn_text
        return en_text
    
    def clean_command(self, command):
        """Remove filler words and clean up command"""
        # Bangla to English command translation
        bangla_commands = {
            # Open/Close commands
            "খোলো": "open",
            "খোল": "open", 
            "ঢোকো": "open",
            "ঢুকো": "open",
            "দেখো": "open",
            "দেখাও": "open",
            "যাও": "open",
            "চালু করো": "open",
            "চালু কর": "open",
            "বন্ধ করো": "close",
            "বন্ধ কর": "close",
            
            # Settings - সেটিংস
            "সেটিংস": "settings",
            "সেটিং": "setting",
            "কন্ট্রোল প্যানেল": "control panel",
            "উইন্ডোজ সেটিংস": "windows settings",
            "পিসি সেটিংস": "pc settings",
            
            # Display & Screen - ডিসপ্লে
            "ডিসপ্লে": "display",
            "স্ক্রিন": "screen",
            "ব্রাইটনেস": "brightness",
            "রেজোলিউশন": "resolution",
            "সিস্টেম": "system",
            
            # Sound - সাউন্ড
            "সাউন্ড": "sound",
            "অডিও": "audio",
            "ভলিউম": "volume",
            "স্পিকার": "speaker",
            
            # Network - নেটওয়ার্ক
            "নেটওয়ার্ক": "network",
            "ওয়াইফাই": "wifi",
            "ওয়াই ফাই": "wifi",
            "ইন্টারনেট": "internet",
            "ব্লুটুথ": "bluetooth",
            "ইথারনেট": "ethernet",
            "ভিপিএন": "vpn",
            "প্রক্সি": "proxy",
            
            # Power - পাওয়ার
            "পাওয়ার": "power",
            "ব্যাটারি": "battery",
            "স্লিপ": "sleep",
            
            # Storage - স্টোরেজ
            "স্টোরেজ": "storage",
            "ডিস্ক": "disk",
            "ড্রাইভ": "drive",
            
            # Devices - ডিভাইস
            "ডিভাইস": "devices",
            "প্রিন্টার": "printer",
            "মাউস": "mouse",
            "টাচপ্যাড": "touchpad",
            "কীবোর্ড": "keyboard",
            
            # Personalization - ব্যক্তিগতকরণ
            "পার্সোনালাইজেশন": "personalization",
            "ব্যাকগ্রাউন্ড": "background",
            "ওয়ালপেপার": "wallpaper",
            "কালার": "colors",
            "থিম": "themes",
            "লক স্ক্রিন": "lock screen",
            "টাস্কবার": "taskbar",
            
            # Apps - অ্যাপস
            "অ্যাপস": "apps",
            "অ্যাপ": "app",
            "প্রোগ্রাম": "programs",
            "স্টার্টআপ": "startup",
            
            # Accounts - অ্যাকাউন্ট
            "অ্যাকাউন্ট": "accounts",
            "ইউজার": "user",
            "পাসওয়ার্ড": "password",
            "সাইন ইন": "sign in",
            
            # Time & Language - সময় ও ভাষা
            "তারিখ": "date",
            "সময়": "time",
            "ভাষা": "language",
            "রিজিওন": "region",
            
            # Privacy & Security - গোপনীয়তা
            "প্রাইভেসি": "privacy",
            "গোপনীয়তা": "privacy",
            "সিকিউরিটি": "security",
            "নিরাপত্তা": "security",
            "ফায়ারওয়াল": "firewall",
            
            # Updates - আপডেট
            "আপডেট": "update",
            "আপডেটস": "updates",
            
            # System Tools - সিস্টেম টুলস
            "ডিভাইস ম্যানেজার": "device manager",
            "টাস্ক ম্যানেজার": "task manager",
            "ডিস্ক ম্যানেজমেন্ট": "disk management",
            "সার্ভিস": "services",
            "রেজিস্ট্রি": "registry",
            
            # Applications
            "ক্রোম": "chrome",
            "ক্রম": "chrome",
            "গুগল": "google",
            "নোটপ্যাড": "notepad",
            "ক্যালকুলেটর": "calculator",
            "ফাইল": "file",
            "ফোল্ডার": "folder",
            
            # Drives & Folders
            "ডি ড্রাইভ": "d drive",
            "সি ড্রাইভ": "c drive",
            "ডাউনলোড": "downloads",
            "ডকুমেন্ট": "documents",
            "ডেস্কটপ": "desktop",
            
            # Custom folders (Bangla pronunciation)
            "ব্লেন্ডার": "blender",
            "গেম": "games",
            "গেমস": "games",
            "মুভি": "movies",
            "মুভিস": "movies",
            "ছবি": "pics",
            "ফটো": "photo",
            "কোর্স": "courses",
            "নোট": "notes",
            "ওয়েডিং": "wedding",
            "ওয়ার্কস্পেস": "workspace",
            
            # Actions
            "খুঁজো": "search",
            "খুজ": "search",
            "সার্চ": "search",
            "ছোট করো": "minimize",
            "বড় করো": "maximize",
            
            # Questions
            "কেমন আছো": "how are you",
            "শুনতে পাচ্ছো": "do you hear me",
            
            # Polite words (to remove)
            "দয়া করে": "",
            "প্লিজ": "",
            "আমার": "",
            "এ": "",
            "ই": "",
            "তে": "",
        }
        
        # Replace Bangla words with English equivalents
        for bangla, english in bangla_commands.items():
            if bangla in command:
                command = command.replace(bangla, english)
        
        # Remove common filler words (English) - only as standalone words
        filler_words = ["please", "can you", "could you", "would you", "my", "the"]
        
        for word in filler_words:
            # Use word boundaries to remove only standalone words
            command = command.replace(f" {word} ", " ")
            # Also remove if at start or end
            if command.startswith(f"{word} "):
                command = command[len(word)+1:]
            if command.endswith(f" {word}"):
                command = command[:-len(word)-1]
        
        # Remove extra spaces
        command = " ".join(command.split())
        
        return command.strip()
    
    def listen(self):
        """Listen to user's voice command"""
        try:
            with sr.Microphone() as source:
                print("\n🎤 Listening...")
                self.listener.adjust_for_ambient_noise(source, duration=0.5)
                voice = self.listener.listen(source, timeout=5, phrase_time_limit=8)
                
                print("🔄 Processing...")
                
                # Try to recognize based on language setting
                command = None
                
                if self.language == "both":
                    # Try Bangla first, then English
                    try:
                        command = self.listener.recognize_google(voice, language="bn-BD")
                        self.detected_language = "bn"
                        print(f"🇧🇩 Bangla detected")
                    except:
                        try:
                            command = self.listener.recognize_google(voice, language="en-US")
                            self.detected_language = "en"
                            print(f"🇺🇸 English detected")
                        except:
                            pass
                elif self.language == "bn-BD":
                    command = self.listener.recognize_google(voice, language="bn-BD")
                    self.detected_language = "bn"
                else:  # Default to English
                    command = self.listener.recognize_google(voice, language="en-US")
                    self.detected_language = "en"
                
                if command:
                    command = command.lower()
                    print(f"👤 You: {command}")
                    return command
                else:
                    if self.detected_language == "bn":
                        self.speak("দুঃখিত, আমি বুঝতে পারিনি")
                    else:
                        self.speak("Sorry, I couldn't understand that.")
                    return ""
                
        except sr.WaitTimeoutError:
            return ""
        except sr.UnknownValueError:
            if self.detected_language == "bn":
                self.speak("দুঃখিত, আমি বুঝতে পারিনি")
            else:
                self.speak("Sorry, I couldn't understand that.")
            return ""
        except Exception as e:
            print(f"Error: {e}")
            return ""
    
    def get_time(self):
        """Get current time"""
        now = datetime.datetime.now()
        current_time = now.strftime("%I:%M %p")
        response = self.get_response(
            f"The time is {current_time}",
            f"এখন সময় {current_time}"
        )
        self.speak(response)
    
    def get_date(self):
        """Get current date"""
        now = datetime.datetime.now()
        current_date = now.strftime("%B %d, %Y")
        day = now.strftime("%A")
        response = self.get_response(
            f"Today is {day}, {current_date}",
            f"আজ {day}, {current_date}"
        )
        self.speak(response)
    
    def greet_user(self):
        """Greet user based on time"""
        hour = datetime.datetime.now().hour
        
        if 0 <= hour < 12:
            greeting = "Good morning"
        elif 12 <= hour < 18:
            greeting = "Good afternoon"
        else:
            greeting = "Good evening"
        
        self.speak(f"{greeting}! I am {self.name}, your personal AI assistant. How can I help you today?")
    
    def save_learned_command(self, command, action_type, parameters):
        """Save a newly learned command"""
        self.learned_commands[command] = {
            "action": action_type,
            "parameters": parameters
        }
        
        # Update the learned_commands.py file
        try:
            with open(self.learned_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Add new command to the dictionary
            new_entry = f'    "{command}": {{"action": "{action_type}", "parameters": {parameters}}},'
            
            # Find the LEARNED_COMMANDS dict and add the entry
            if "LEARNED_COMMANDS = {" in content:
                dict_start = content.find("LEARNED_COMMANDS = {")
                dict_end = content.find("}", dict_start) 
                
                # Insert before the closing brace
                updated_content = content[:dict_end] + "\n" + new_entry + "\n" + content[dict_end:]
                
                with open(self.learned_file, 'w', encoding='utf-8') as f:
                    f.write(updated_content)
                
                print(f"✅ Learned: '{command}'")
        except Exception as e:
            print(f"Note: Could not save learned command: {e}")
    
    def check_learned_commands(self, command):
        """Check if command was previously learned"""
        for learned_cmd, details in self.learned_commands.items():
            if learned_cmd in command:
                return details
        return None
    
    def handle_conversation(self, command):
        """Handle casual conversation"""
        if not self.conversational_mode:
            return False
        
        # Check conversation responses
        for key, response in CONVERSATION_RESPONSES.items():
            if key in command:
                self.speak(response)
                return True
        
        return False
    
    def learn_new_command(self, command):
        """Learn a new command from user"""
        self.speak("I don't know how to do that yet. Would you like to teach me?")
        self.speak("Say YES to teach me, or NO to skip")
        
        response = self.listen()
        
        if response and ("yes" in response or "হ্যাঁ" in response or "teach" in response):
            self.speak("What should I do? Say OPEN followed by app name, or WEBSITE followed by URL")
            instruction = self.listen()
            
            if instruction:
                if "open" in instruction:
                    app_name = instruction.replace("open", "").strip()
                    self.save_learned_command(command, "open_application", {"app": app_name})
                    self.speak(f"Got it! Next time you say '{command}', I'll open {app_name}")
                    return True
                elif "website" in instruction:
                    url = instruction.replace("website", "").strip()
                    if not url.startswith("http"):
                        url = f"https://{url}"
                    self.save_learned_command(command, "open_website", {"url": url})
                    self.speak(f"Understood! Next time you say '{command}', I'll open that website")
                    return True
        
        self.speak("Okay, no problem!")
        return False
    
    def open_drive(self, drive_letter):
        """Open a specific drive"""
        try:
            drive = f"{drive_letter.upper()}:\\"
            if os.path.exists(drive):
                response = self.get_response(
                    f"Opening {drive_letter} drive",
                    f"{drive_letter} ড্রাইভ খুলছি"
                )
                self.speak(response)
                os.system(f"explorer {drive}")
                return True
            else:
                response = self.get_response(
                    f"{drive_letter} drive not found",
                    f"{drive_letter} ড্রাইভ পাওয়া যায়নি"
                )
                self.speak(response)
                return False
        except:
            return False
    
    def open_path(self, path):
        """Open a specific file or folder path"""
        try:
            if os.path.exists(path):
                self.speak(f"Opening")
                os.system(f'explorer "{path}"')
                return True
            else:
                self.speak(f"Path not found")
                return False
        except:
            return False
    
    def open_settings(self, setting_name):
        """Open Windows Settings"""
        settings = {
            # Main Windows Settings
            "settings": "ms-settings:",
            "windows settings": "ms-settings:",
            "pc settings": "ms-settings:",
            
            # System Settings
            "system settings": "ms-settings:display",
            "display settings": "ms-settings:display",
            "display": "ms-settings:display",
            "screen": "ms-settings:display",
            "brightness": "ms-settings:display",
            "resolution": "ms-settings:display",
            
            "sound settings": "ms-settings:sound",
            "sound": "ms-settings:sound",
            "audio": "ms-settings:sound",
            "volume": "ms-settings:sound",
            
            "notifications": "ms-settings:notifications",
            "notification": "ms-settings:notifications",
            
            "power settings": "ms-settings:powersleep",
            "power": "ms-settings:powersleep",
            "sleep": "ms-settings:powersleep",
            "battery": "ms-settings:batterysaver",
            
            "storage": "ms-settings:storagesense",
            "storage settings": "ms-settings:storagesense",
            "disk space": "ms-settings:storagesense",
            
            # Bluetooth & Devices
            "bluetooth": "ms-settings:bluetooth",
            "bluetooth settings": "ms-settings:bluetooth",
            
            "devices": "ms-settings:connecteddevices",
            "printers": "ms-settings:printers",
            "printer": "ms-settings:printers",
            
            "mouse": "ms-settings:mousetouchpad",
            "mouse settings": "ms-settings:mousetouchpad",
            "touchpad": "ms-settings:mousetouchpad",
            
            "keyboard": "ms-settings:keyboard",
            "keyboard settings": "ms-settings:keyboard",
            
            # Network & Internet
            "network": "ms-settings:network",
            "network settings": "ms-settings:network-status",
            "wifi": "ms-settings:network-wifi",
            "wifi settings": "ms-settings:network-wifi",
            "internet": "ms-settings:network",
            "ethernet": "ms-settings:network-ethernet",
            "vpn": "ms-settings:network-vpn",
            "proxy": "ms-settings:network-proxy",
            
            # Personalization
            "personalization": "ms-settings:personalization",
            "background": "ms-settings:personalization-background",
            "wallpaper": "ms-settings:personalization-background",
            "colors": "ms-settings:colors",
            "color settings": "ms-settings:colors",
            "themes": "ms-settings:themes",
            "theme": "ms-settings:themes",
            "lock screen": "ms-settings:lockscreen",
            "start menu": "ms-settings:personalization-start",
            "taskbar": "ms-settings:taskbar",
            "taskbar settings": "ms-settings:taskbar",
            
            # Apps
            "apps": "ms-settings:appsfeatures",
            "apps settings": "ms-settings:appsfeatures",
            "installed apps": "ms-settings:appsfeatures",
            "default apps": "ms-settings:defaultapps",
            "startup apps": "ms-settings:startupapps",
            "startup": "ms-settings:startupapps",
            
            # Accounts
            "accounts": "ms-settings:accounts",
            "your info": "ms-settings:yourinfo",
            "email accounts": "ms-settings:emailandaccounts",
            "sign in": "ms-settings:signinoptions",
            "password": "ms-settings:signinoptions",
            
            # Time & Language
            "time settings": "ms-settings:dateandtime",
            "date and time": "ms-settings:dateandtime",
            "language": "ms-settings:language",
            "language settings": "ms-settings:regionlanguage",
            "region": "ms-settings:regionlanguage",
            
            # Gaming
            "gaming": "ms-settings:gaming",
            "game mode": "ms-settings:gaming-gamemode",
            "xbox": "ms-settings:gaming-gamebar",
            "game bar": "ms-settings:gaming-gamebar",
            
            # Accessibility
            "accessibility": "ms-settings:easeofaccess",
            "ease of access": "ms-settings:easeofaccess",
            "narrator": "ms-settings:easeofaccess-narrator",
            "magnifier": "ms-settings:easeofaccess-magnifier",
            
            # Privacy & Security
            "privacy": "ms-settings:privacy",
            "privacy settings": "ms-settings:privacy",
            "security": "ms-settings:windowsdefender",
            "windows security": "ms-settings:windowsdefender",
            "firewall": "ms-settings:windowsdefender",
            "camera privacy": "ms-settings:privacy-webcam",
            "microphone privacy": "ms-settings:privacy-microphone",
            "location": "ms-settings:privacy-location",
            
            # Windows Update
            "windows update": "ms-settings:windowsupdate",
            "update": "ms-settings:windowsupdate",
            "updates": "ms-settings:windowsupdate",
            "check updates": "ms-settings:windowsupdate",
            
            # System Tools
            "device manager": "devmgmt.msc",
            "task manager": "taskmgr",
            "disk management": "diskmgmt.msc",
            "services": "services.msc",
            "registry": "regedit",
            "registry editor": "regedit",
            "system information": "msinfo32",
            "resource monitor": "resmon",
            "performance monitor": "perfmon",
            
            # Control Panel Items
            "control panel": "control",
            "programs and features": "appwiz.cpl",
            "uninstall programs": "appwiz.cpl",
            "user accounts": "control userpasswords2",
            "system properties": "sysdm.cpl",
            "internet options": "inetcpl.cpl",
            "mouse properties": "main.cpl",
            "sound properties": "mmsys.cpl",
            "date time": "timedate.cpl",
            "region settings": "intl.cpl",
            "power options": "powercfg.cpl",
            "windows features": "optionalfeatures",
            
            # Advanced System
            "environment variables": "rundll32 sysdm.cpl,EditEnvironmentVariables",
            "disk cleanup": "cleanmgr",
            "defragment": "dfrgui",
            "optimize drives": "dfrgui",
            "backup": "sdclt",
            "recovery": "rstrui",
            "system restore": "rstrui",
            "character map": "charmap",
            "fonts": "control fonts",
            "snipping tool": "snippingtool",
            "screen sketch": "ms-screensketch:",
        }
        
        for key, value in settings.items():
            if key in setting_name:
                self.speak(f"Opening {key}")
                os.system(f"start {value}")
                return True
        
        return False
    
    def open_application(self, app_name):
        """Open applications"""
        apps = {
            "chrome": "chrome",
            "google chrome": "chrome",
            "browser": "chrome",
            
            "notepad": "notepad",
            
            "calculator": "calc",
            "calc": "calc",
            
            "paint": "mspaint",
            
            "file explorer": "explorer",
            "explorer": "explorer",
            
            "vs code": "code",
            "visual studio code": "code",
            "code": "code",
            
            "cmd": "cmd",
            "command prompt": "cmd",
            
            "powershell": "powershell",
            
            "word": "winword",
            "microsoft word": "winword",
            
            "excel": "excel",
            "microsoft excel": "excel",
            
            "powerpoint": "powerpnt",
            "microsoft powerpoint": "powerpnt",
        }
        
        for key, value in apps.items():
            if key in app_name:
                self.speak(f"Opening {key}")
                os.system(f"start {value}")
                return True
        
        return False
    
    def web_search(self, query):
        """Search on web"""
        self.speak(f"Searching for {query}")
        webbrowser.open(f"https://www.google.com/search?q={query}")
    
    def open_website(self, command):
        """Open websites"""
        websites = {
            "youtube": "https://www.youtube.com",
            "google": "https://www.google.com",
            "facebook": "https://www.facebook.com",
            "twitter": "https://www.twitter.com",
            "github": "https://www.github.com",
            "gmail": "https://mail.google.com",
            "linkedin": "https://www.linkedin.com",
        }
        
        for site, url in websites.items():
            if site in command:
                self.speak(f"Opening {site}")
                webbrowser.open(url)
                return True
        
        return False
    
    def close_window(self):
        """Close the current active window"""
        self.speak("Closing current window")
        pyautogui.hotkey('alt', 'f4')
    
    def minimize_window(self):
        """Minimize the current active window"""
        self.speak("Minimizing window")
        pyautogui.hotkey('win', 'down')
    
    def maximize_window(self):
        """Maximize the current active window"""
        self.speak("Maximizing window")
        pyautogui.hotkey('win', 'up')
    
    def switch_window(self):
        """Switch between open windows"""
        self.speak("Switching window")
        pyautogui.hotkey('alt', 'tab')
    
    def show_desktop(self):
        """Show desktop"""
        self.speak("Showing desktop")
        pyautogui.hotkey('win', 'd')
    
    def take_screenshot(self):
        """Take a screenshot"""
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"screenshot_{timestamp}.png"
        
        self.speak("Taking screenshot")
        screenshot = pyautogui.screenshot()
        screenshot.save(filename)
        self.speak(f"Screenshot saved as {filename}")
    
    def create_folder(self, folder_name):
        """Create a new folder"""
        try:
            Path(folder_name).mkdir(exist_ok=True)
            self.speak(f"Folder {folder_name} created successfully")
        except Exception as e:
            self.speak("Sorry, I couldn't create the folder")
            print(f"Error: {e}")
    
    def shutdown_system(self):
        """Shutdown the system"""
        self.speak("Shutting down the system in 30 seconds. Say cancel to abort.")
        os.system("shutdown /s /t 30")
    
    def restart_system(self):
        """Restart the system"""
        self.speak("Restarting the system in 30 seconds. Say cancel to abort.")
        os.system("shutdown /r /t 30")
    
    def cancel_shutdown(self):
        """Cancel shutdown/restart"""
        os.system("shutdown /a")
        self.speak("Shutdown cancelled")
    
    def ask_llm(self, question):
        """Ask LLM a question and get response"""
        if self.llm_brain and self.llm_brain.available:
            response = self.llm_brain.answer_question(question)
            if response:
                return response
        return None
    
    def use_llm_for_command(self, command):
        """Try to use LLM to understand and execute natural language command"""
        if not self.llm_brain or not self.llm_brain.available:
            return False
        
        # Ask LLM to detect command intent
        result = self.llm_brain.detect_command(command)
        
        if result["type"] == "OPEN_APP":
            app = result["details"]
            self.speak(f"Opening {app}")
            self.open_application(app)
            return True
        
        elif result["type"] == "OPEN_WEBSITE":
            site = result["details"]
            self.speak(f"Opening {site}")
            webbrowser.open(f"https://{site}" if not site.startswith("http") else site)
            return True
        
        elif result["type"] == "SEARCH_WEB":
            query = result["details"]
            self.web_search(query)
            return True
        
        elif result["type"] == "QUESTION":
            # Answer using LLM
            answer = self.llm_brain.answer_question(command)
            if answer:
                self.speak(answer)
                return True
        
        elif result["type"] == "CASUAL_CHAT":
            # Have casual conversation with LLM
            response = self.llm_brain.chat(command)
            if response:
                self.speak(response)
                return True
        
        return False
    
    def process_command(self, command):
        """Process and execute commands"""
        
        if not command:
            return True
        
        # Store original command for display
        original_command = command
        
        # Remove wake word if present
        if self.name.lower() in command:
            command = command.replace(self.name.lower(), "").strip()
        
        # Clean command (remove filler words)
        command = self.clean_command(command)
        
        # Check learned commands first
        learned_action = self.check_learned_commands(command)
        if learned_action:
            action = learned_action.get("action")
            params = learned_action.get("parameters", {})
            
            if action == "open_application":
                self.speak(f"Opening {params.get('app')}")
                os.system(f"start {params.get('app')}")
                return True
            elif action == "open_website":
                self.speak("Opening website")
                webbrowser.open(params.get('url'))
                return True
        
        # Handle casual conversation
        if self.handle_conversation(command):
            return True
        
        # Check if user is testing communication
        if any(phrase in original_command for phrase in ["do you hear me", "can you hear me", "are you listening", "are you there"]):
            self.speak("Yes, I can hear you loud and clear!")
        
        # Time
        elif any(word in command for word in ["time", "clock"]):
            self.get_time()
        
        # Date
        elif any(word in command for word in ["date", "today", "day"]):
            self.get_date()
        
        # Close window/application
        elif any(word in command for word in ["close", "exit window", "close window", "close this", "close it"]):
            self.close_window()
        
        # Minimize window
        elif any(word in command for word in ["minimize", "minimise", "minimize window", "hide window"]):
            self.minimize_window()
        
        # Maximize window
        elif any(word in command for word in ["maximize", "maximise", "maximize window", "full screen"]):
            self.maximize_window()
        
        # Switch window
        elif any(word in command for word in ["switch window", "switch app", "next window", "change window"]):
            self.switch_window()
        
        # Show desktop
        elif any(word in command for word in ["show desktop", "desktop", "hide all"]):
            self.show_desktop()
        
        # Repeat last message
        elif any(phrase in command for phrase in ["repeat", "say again", "speak again", "what did you say"]):
            if self.last_message:
                self.speak(self.last_message)
            else:
                self.speak("I haven't said anything yet")
        
        # Open drive (C drive, D drive, etc.)
        elif "drive" in command:
            # Extract drive letter
            for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
                if f"{letter.lower()} drive" in command or f"{letter}:" in command:
                    self.open_drive(letter)
                    break
            else:
                self.speak("Please specify which drive, like C drive or D drive")
        
        # Settings commands (check for specific keywords first)
        elif any(word in command for word in ["settings", "setting", "control panel", "preferences", "options"]) or \
             ("apps" in command and "open" not in command and len(command.split()) <= 2):
            # If just "apps" or "apps settings", open it directly
            if "apps" in command and "open" not in command:
                self.speak("Opening Apps settings")
                os.system("start ms-settings:appsfeatures")
            elif not self.open_settings(command):
                # If specific setting not found, open main settings
                self.speak("Opening Windows Settings")
                os.system("start ms-settings:")
        
        # Open applications or files
        elif "open" in command:
            app_name = command.replace("open", "").strip()
            
            # Special case: "open file" or "open files" -> File Explorer
            if app_name in ["file", "files", "folder", "folders", ""]:
                self.speak("Opening File Explorer")
                os.system("explorer")
            # Check if it's a settings command
            elif self.open_settings(app_name):
                pass  # Already handled
            # Check shortcuts (downloads, documents, etc.)
            elif app_name in self.shortcuts:
                self.speak(f"Opening {app_name}")
                self.open_path(self.shortcuts[app_name])
            # Check if it's a path like D:\folder or full path
            elif ":\\" in app_name or ":/" in app_name:
                self.open_path(app_name)
            # Check if it starts with drive letter
            elif len(app_name) >= 2 and app_name[0].isalpha() and app_name[1] == ':':
                # It's a drive or path
                if len(app_name) == 2 or (len(app_name) > 2 and app_name[2] in ['\\', '/']):
                    full_path = app_name if '\\' in app_name or '/' in app_name else f"{app_name}\\"
                    self.open_path(full_path)
                else:
                    if not self.open_application(app_name):
                        if not self.open_website(original_command):
                            self.speak(f"I'm not sure how to open {app_name}")
            else:
                if not self.open_application(app_name):
                    if not self.open_website(original_command):
                        # Try as a folder in current directory
                        if os.path.exists(app_name):
                            self.open_path(app_name)
                        else:
                            self.speak(f"I'm not sure how to open {app_name}")
        
        # Web search
        elif any(word in command for word in ["search", "google", "find", "look up"]):
            query = command
            for word in ["search", "google", "find", "look up", "for", "about"]:
                query = query.replace(word, "")
            query = query.strip()
            
            if query:
                self.web_search(query)
            else:
                self.speak("What do you want to search for?")
                query = self.listen()
                if query:
                    query = self.clean_command(query)
                    self.web_search(query)
        
        # Open websites
        elif any(site in command for site in ["youtube", "facebook", "twitter", "github", "gmail", "linkedin"]):
            self.open_website(command)
        
        # Screenshot
        elif "screenshot" in command or "screen shot" in command or "capture screen" in command:
            self.take_screenshot()
        
        # Create folder
        elif "create folder" in command or "new folder" in command or "make folder" in command:
            folder_name = command
            for word in ["create", "new", "make", "folder", "named", "called"]:
                folder_name = folder_name.replace(word, "")
            folder_name = folder_name.strip()
            
            if folder_name:
                self.create_folder(folder_name)
            else:
                self.speak("Please specify the folder name")
        
        # System commands
        elif "shutdown" in command or "shut down" in command:
            self.shutdown_system()
        
        elif "restart" in command or "reboot" in command:
            self.restart_system()
        
        elif "cancel" in command and any(word in command for word in ["shutdown", "restart"]):
            self.cancel_shutdown()
        
        # Greet
        elif any(word in original_command for word in ["hello", "hi", "hey", "good morning", "good afternoon", "good evening"]):
            self.speak(f"Hello! How can I help you?")
        
        # How are you
        elif "how are you" in original_command:
            self.speak("I'm doing great! Thank you for asking. How can I assist you?")
        
        # What can you do
        elif any(phrase in original_command for phrase in ["what can you do", "what you can do", "your features", "help me"]):
            self.speak("I can open applications, search the web, take screenshots, create folders, tell time and date, and control windows. Just ask me!")
        
        # Thank you
        elif "thank" in original_command:
            self.speak("You're welcome! Happy to help!")
        
        # Exit
        elif any(word in command for word in ["exit", "quit", "stop", "bye", "goodbye"]):
            self.speak("Goodbye! Have a great day!")
            return False
        
        # Unknown command - try AI Brain first (Phase 2)
        else:
            # First, try using LLM to understand natural language
            if self.llm_brain and self.llm_brain.available:
                if self.use_llm_for_command(original_command):
                    return True
            
            # If LLM couldn't handle it, offer to learn the command
            self.learn_new_command(original_command)
        
        return True
    
    def run(self):
        """Main run loop"""
        print("="*70)
        print(" "*20 + "🤖 JARVIS AI ASSISTANT 🤖")
        print("="*70)
        
        # AI Brain status
        if self.llm_brain and self.llm_brain.available:
            print(f"\n🧠 AI Brain: ACTIVE (Model: {self.llm_brain.model_name})")
            print("   Natural language understanding enabled!")
        else:
            print("\n🧠 AI Brain: INACTIVE (Using rule-based commands)")
        
        # Mode selection
        print("\n⚙️  Mode Settings:")
        print(f"   🔊 Silent Mode: {'ON' if self.silent_mode else 'OFF'} (type 'silent on/off' to toggle)")
        print(f"   💬 Conversation Mode: {'ON' if self.conversational_mode else 'OFF'} (type 'conversation on/off' to toggle)")
        
        print("\n💡 Say 'exit', 'quit', 'stop', or 'bye' to exit")
        print("💡 You can talk casually with me! Try: 'how are you?', 'what's up?'")
        print("\n📋 Available Commands:")
        print("  - What's the time / date?")
        print("  - Open [application name]")
        print("  - Open D drive / C drive (any drive)")
        print("  - Open downloads / documents / desktop")
        print("  - Close it / Close window")
        print("  - Minimize / Maximize window")
        print("  - Switch window / Show desktop")
        print("  - Search [query]")
        print("  - Open YouTube / Gmail / etc.")
        print("  - Take screenshot")
        print("  - Create folder named [name]")
        print("  - Repeat / Say again")
        print("  - What can you do? (for help)")
        print("  - Shutdown / Restart system")
        print("\n🧠 I can learn new commands! Just say something, and I'll ask you what to do.")
        print("\n" + "="*70 + "\n")
        
        if not self.silent_mode:
            self.greet_user()
        
        while True:
            command = self.listen()
            
            # Handle mode toggles
            if "silent on" in command.lower():
                self.silent_mode = True
                print("🔇 Silent mode activated")
                continue
            elif "silent off" in command.lower():
                self.silent_mode = False
                self.speak("Silent mode deactivated")
                continue
            elif "conversation on" in command.lower():
                self.conversational_mode = True
                self.speak("Conversation mode activated")
                continue
            elif "conversation off" in command.lower():
                self.conversational_mode = False
                self.speak("Conversation mode deactivated")
                continue
            
            if not self.process_command(command):
                break
            
            print("\n" + "-"*70)

def main():
    """Main function"""
    try:
        jarvis = JarvisAssistant()
        jarvis.run()
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user.")
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    main()
