# 🇧🇩 Jarvis Setup Guide (Bangla)

তোমার PC এর নির্দিষ্ট folder খোলার জন্য Jarvis কে customize করো!

## 📁 Custom Folder Add করা

### Step 1: File খোলো
`custom_shortcuts.py` file টি open করো।

### Step 2: Path Add করো

```python
CUSTOM_SHORTCUTS = {
    "taz": "D:\\Taz",
    "projects": "D:\\My Projects",
    "work": "D:\\Work Files",
    # এখানে তোমার folder add করো
}
```

### উদাহরণ:

যদি তোমার একটা folder থাকে `D:\Taz\Price Reports`, তাহলে লিখো:

```python
CUSTOM_SHORTCUTS = {
    "taz": "D:\\Taz",
    "price": "D:\\Taz\\Price Reports",
}
```

**Important:** Windows path এ `\` এর জায়গায় `\\` (double backslash) ব্যবহার করতে হবে।

### Step 3: Save করো
File save করো (Ctrl+S)

### Step 4: Jarvis চালু করো
```bash
python jarvis.py
```

### Step 5: Command বলো
এখন বলো:
- **"Open Taz"** → D:\Taz খুলবে
- **"Open price"** → D:\Taz\Price Reports খুলবে

---

## 🎤 Voice Commands (Bangla ভাবনায়)

### Folder খোলা
- "Open Taz" → D:\Taz folder
- "Open D drive" → D: drive
- "Open downloads" → Downloads folder
- "Open desktop" → Desktop

### Application খোলা
- "Open Chrome"
- "Open Notepad"
- "Open Calculator"

### Window Control
- "Close it" → বর্তমান window close
- "Minimize window" → Minimize করবে
- "Show desktop" → Desktop দেখাবে

### Search
- "Search Python tutorial" → Google এ search করবে

### Repeat
- "Repeat" → আবার বলবে
- "Say again" → আবার বলবে

### Exit
- "Bye" / "Exit" → বন্ধ হবে

---

## 🔧 Troubleshooting (সমস্যা সমাধান)

### 1. Folder খুলছে না?
- Path ঠিক আছে কিনা check করো
- `\\` (double backslash) ব্যবহার করেছো কিনা দেখো
- Folder টি exist করে কিনা verify করো

### 2. Voice শুনছে না?
- Microphone connected আছে কিনা check করো
- Windows microphone permission দেওয়া আছে কিনা দেখো
- `python mic_test.py` run করে test করো

### 3. Application খুলছে না?
- Application টি installed আছে কিনা verify করো
- Full application name বলার চেষ্টা করো

---

## 📋 Common Paths (সচরাচর ব্যবহৃত)

```python
CUSTOM_SHORTCUTS = {
    # Personal folders
    "taz": "D:\\Taz",
    "personal": "D:\\Taz\\Personal AI Assistent",
    "jarvis": "D:\\Taz\\Personal AI Assistent\\jarvis-assistant",
    
    # Work folders
    "projects": "D:\\Projects",
    "work": "D:\\Work",
    "code": "D:\\Code",
    
    # Documents
    "reports": "D:\\Reports",
    "documents": "C:\\Users\\YourName\\Documents",
    
    # Media
    "movies": "E:\\Movies",
    "songs": "E:\\Music",
}
```

---

## 🎯 Tips

1. **Short names ব্যবহার করো** - বলতে সহজ হবে
   - ✅ "taz" → ভালো
   - ❌ "my_taz_folder_for_work" → বড় হয়ে গেছে

2. **Lowercase ব্যবহার করো** - voice recognition ভালো কাজ করে
   - ✅ "projects" 
   - ❌ "PROJECTS"

3. **Commonly used folders add করো** - যেগুলো বারবার খোলো

4. **Test করো** - Add করার পর test command বলো

---

## 🚀 Next Steps

তুমি চাইলে আরো advanced features add করতে পারো:
- Phase 2: Local AI model integration
- Phase 3: Multi-step automation
- Phase 4: Memory & reminders
- Phase 5: Full PC control

**এখনকার জন্য Phase 1 তোমার PC control করার জন্য যথেষ্ট!**

---

কোনো সমস্যা হলে `commands_reference.md` দেখো অথবা `python mic_test.py` দিয়ে test করো।

**Happy voice controlling! 🎤✨**
