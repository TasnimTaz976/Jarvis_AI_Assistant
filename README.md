# 🤖 Jarvis - Personal AI Assistant

A voice-controlled personal AI assistant built with Python, inspired by Iron Man's Jarvis.

## 🌐 Language Support

- ✅ **English** (en-US)
- ✅ **বাংলা / Bangla** (bn-BD)
- ✅ **Bilingual** (Both English & Bangla)

**[📖 বাংলা Commands দেখুন](BANGLA_COMMANDS.md)**

## 📋 Features

### Phase 1 - Basic Voice Assistant ✅ COMPLETE
- ✅ Voice input (Speech-to-Text)
- ✅ Voice output (Text-to-Speech)
- ✅ Open applications (Chrome, VS Code, Notepad, etc.)
- ✅ **Open drives (C:, D:, E:, etc.)**
- ✅ **Open system folders (Downloads, Documents, Desktop, etc.)**
- ✅ **Custom folder shortcuts** ([See MY_FOLDERS.md](MY_FOLDERS.md))
- ✅ **PC Settings Control (115+ settings)** ([See PC_SETTINGS_GUIDE.md](PC_SETTINGS_GUIDE.md))
- ✅ **Windows Settings (Display, Sound, WiFi, Bluetooth, etc.)**
- ✅ **Control Panel & System Tools**
- ✅ **Advanced System Utilities**
- ✅ Web search functionality
- ✅ Open websites (YouTube, Gmail, GitHub, etc.)
- ✅ Window control (close, minimize, maximize, switch)
- ✅ System commands (shutdown, restart)
- ✅ Take screenshots
- ✅ Create folders
- ✅ Tell time and date
- ✅ **Repeat last message**
- ✅ **Natural language with filler word filtering**
- ✅ **Self-learning system** ([See LEARNING_GUIDE.md](LEARNING_GUIDE.md))
- ✅ **Conversational mode (50+ responses)**
- ✅ **Silent mode toggle**

### Phase 2 - AI Brain 🆕 COMPLETE
- ✅ **Local LLM Integration (Ollama)** 🧠
- ✅ **Natural Language Understanding** - বুঝতে পারে যেকোনো ভাষায়
- ✅ **Question Answering** - General questions এর উত্তর দেয়
- ✅ **Command Detection** - Complex commands বুঝতে পারে
- ✅ **Casual Conversation** - Naturally কথা বলতে পারে
- ✅ **Context-Aware** - আগের conversation মনে রাখে

**[📖 AI Brain Setup - PHASE2_AI_BRAIN.md দেখুন](PHASE2_AI_BRAIN.md)**

## 🚀 Installation

### Prerequisites
- Python 3.11+ (3.13 recommended)
- Microphone
- Speakers/Headphones

### Setup

1. **Clone/Download this repository**

2. **Create virtual environment** (recommended)
```bash
python -m venv jarvis_env
jarvis_env\Scripts\activate  # Windows
```

3. **Install required packages**
```bash
pip install speechrecognition pyttsx3 pyaudio pyautogui keyboard
```

## 🎯 Usage

### Test Your Setup

1. **Test Microphone**
```bash
python mic_test.py
```

2. **Test Text-to-Speech**
```bash
python tts_test.py
```

3. **Test Basic Commands**
```bash
python first_command.py
```

### Run Full Jarvis Assistant

```bash
python jarvis.py
```

## 🎤 Available Commands

### Basic Commands
- "What's the time?"
- "What's the date?"
- "Hello Jarvis"

### Open Applications
- "Open Chrome"
- "Open VS Code"
- "Open Notepad"
- "Open Calculator"
- "Open File Explorer"

### PC Settings & Control (115+ settings available!)
**[📖 Complete Settings Guide](PC_SETTINGS_GUIDE.md)**

#### Windows Settings
- "Open settings"
- "Open display settings"
- "Open sound settings"
- "Open wifi settings"
- "Open bluetooth"
- "Open power settings"
- "Open storage settings"

#### System Tools
- "Open task manager"
- "Open device manager"
- "Open control panel"
- "Open disk management"
- "Open system information"

#### Bengali Examples
- "সেটিংস খোলো" (Open settings)
- "ব্লুটুথ খোলো" (Open bluetooth)
- "ওয়াইফাই খোলো" (Open wifi)
- "টাস্ক ম্যানেজার খোলো" (Open task manager)

### Custom Folder Shortcuts
**[📖 See MY_FOLDERS.md for full list](MY_FOLDERS.md)**
- "Open Blender"
- "Open Games"
- "Open Movies"
- "Open Level 3"
- "Open Workspace"

### Web Commands
- "Search for [query]"
- "Open YouTube"
- "Open Gmail"
- "Open GitHub"

### Window Control
- "Close window" / "Close it"
- "Minimize window"
- "Maximize window"
- "Switch window"
- "Show desktop"

### Automation
- "Take screenshot"
- "Create folder named [name]"

### System Commands
- "Shutdown system" (30-second delay)
- "Restart system" (30-second delay)
- "Cancel" (cancel shutdown/restart)

### Self-Learning & Conversation
**[📖 See LEARNING_GUIDE.md for details](LEARNING_GUIDE.md)**
- Teach new commands: "Open [something new]" → Jarvis will ask to learn
- Casual conversation: "How are you?", "You are awesome"
- Mode controls: "Silent on/off", "Conversation on/off"

### Exit
- "Exit" / "Quit" / "Stop" / "Bye"

## 📁 Project Structure

```
jarvis-assistant/
│
├── jarvis.py              # Main advanced assistant
├── first_command.py       # Basic command assistant
├── mic_test.py           # Test microphone
├── tts_test.py           # Test text-to-speech
├── config.py             # Configuration settings
├── README.md             # This file
│
└── jarvis_env/           # Virtual environment
```

## ⚙️ Configuration

Edit `config.py` to customize:
- Assistant name and wake word
- Voice speed and volume
- **Language preference (English/Bangla/Both)**
- Enable/disable features
- Add custom applications and websites

### Language Settings:
```python
LANGUAGE = "both"    # English + Bangla (Default)
LANGUAGE = "en-US"   # English only
LANGUAGE = "bn-BD"   # Bangla only
```

**বাংলায় command দিতে চাইলে:** [BANGLA_COMMANDS.md](BANGLA_COMMANDS.md) দেখুন

## 🛠️ Troubleshooting

### Microphone not working
- Check microphone permissions in Windows Settings
- Make sure microphone is set as default recording device
- Run `mic_test.py` to diagnose

### PyAudio installation issues
```bash
pip install pipwin
pipwin install pyaudio
```
Or download the wheel directly for your Python version.

### Speech recognition not working
- Check internet connection (Google Speech Recognition needs internet)
- Speak clearly and not too fast
- Reduce background noise

## 📚 Roadmap

### Phase 2 - AI Brain (Coming Soon)
- Local LLM integration
- Natural language understanding
- Conversational AI

### Phase 3 - Smart Commands
- Multi-step command execution
- File system navigation
- Advanced automation

### Phase 4 - Memory & Context
- Remember user preferences
- Task reminders
- Conversation history

### Phase 5 - Full Jarvis Mode
- Complete PC control
- Email integration
- Smart notifications
- Workflow automation

## 📦 Dependencies

- `speechrecognition` - Convert speech to text
- `pyttsx3` - Text-to-speech engine
- `pyaudio` - Microphone access
- `pyautogui` - Screen automation
- `keyboard` - Keyboard control

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests

## 📝 License

This project is open source and available for personal use.

## 🙏 Acknowledgments

- Inspired by Iron Man's Jarvis
- Built with Python and open-source libraries

---

**Note:** This is Phase 1 of the project. More advanced features (AI integration, memory, etc.) will be added in future phases.

## 📞 Support

If you encounter issues:
1. Check the troubleshooting section
2. Run test files to identify the problem
3. Make sure all dependencies are installed correctly

---

**Created with ❤️ for personal AI assistant enthusiasts**
