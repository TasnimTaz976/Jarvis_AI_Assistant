"""
Configuration file for Jarvis Assistant
Customize your assistant settings here
"""

# Assistant Configuration
ASSISTANT_NAME = "Jarvis"
WAKE_WORD = "jarvis"  # Say this word to activate

# Voice Settings
VOICE_RATE = 175  # Speed of speech (150-200 recommended)
VOICE_VOLUME = 0.9  # Volume (0.0 to 1.0)
VOICE_GENDER = 0  # 0 for male, 1 for female (if available)

# Language Settings
# Supported: "en-US" (English), "bn-BD" (Bangla), "both" (Bilingual)
LANGUAGE = "both"  # Change to "en-US" for English only, "bn-BD" for Bangla only

# Speech Recognition Settings
TIMEOUT = 5  # Seconds to wait for speech
PHRASE_TIME_LIMIT = 8  # Max seconds for each phrase
AMBIENT_NOISE_DURATION = 0.5  # Seconds to adjust for ambient noise

# Application Paths (customize if needed)
APPLICATIONS = {
    "chrome": "chrome",
    "notepad": "notepad",
    "calculator": "calc",
    "paint": "mspaint",
    "explorer": "explorer",
    "vs code": "code",
    "cmd": "cmd",
    "powershell": "powershell",
}

# Website URLs
WEBSITES = {
    "youtube": "https://www.youtube.com",
    "google": "https://www.google.com",
    "facebook": "https://www.facebook.com",
    "twitter": "https://www.twitter.com",
    "github": "https://www.github.com",
    "gmail": "https://mail.google.com",
    "linkedin": "https://www.linkedin.com",
}

# Features (Enable/Disable)
ENABLE_GREETINGS = True
ENABLE_TIME_DATE = True
ENABLE_WEB_SEARCH = True
ENABLE_SYSTEM_CONTROL = True  # Shutdown, restart, etc.
ENABLE_AUTOMATION = True  # Screenshots, folder creation, etc.

# Paths
SCREENSHOT_FOLDER = "screenshots"
LOGS_FOLDER = "logs"

# Debug Mode
DEBUG = True  # Set to False to hide debug messages

# AI Brain Settings (Phase 2)
ENABLE_LLM = True  # Enable local LLM for natural language understanding
LLM_MODEL = "llama3.2"  # Ollama model name (llama3.2 = 3B, fast & good)
LLM_URL = "http://localhost:11434"  # Ollama API endpoint
