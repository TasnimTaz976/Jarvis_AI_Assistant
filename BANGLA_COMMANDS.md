# 🇧🇩 Jarvis - বাংলা Voice Commands

Jarvis এখন **বাংলা এবং ইংরেজি দুটোতেই** কাজ করবে! 🎤

## ⚙️ Setup

`config.py` file এ `LANGUAGE` setting দেখো:
```python
LANGUAGE = "both"  # বাংলা + ইংরেজি দুটোই
# LANGUAGE = "bn-BD"  # শুধু বাংলা
# LANGUAGE = "en-US"  # শুধু ইংরেজি
```

---

## 🎤 বাংলা Commands

### 📅 সময় ও তারিখ

**বাংলায় বলো:**
- "সময় কত?"
- "এখন কয়টা বাজে?"
- "আজকের তারিখ কত?"
- "আজ কি বার?"

**ইংরেজিতে:**
- "What's the time?"
- "What's the date?"

---

### 🚀 Application খোলা

**বাংলায়:**
- "ক্রোম খোলো" / "ক্রোম চালু করো"
- "নোটপ্যাড খোলো"
- "ক্যালকুলেটর খোলো"
- "ফাইল খোলো" (File Explorer)

**ইংরেজিতে:**
- "Open Chrome"
- "Open Notepad"
- "Open Calculator"
- "Open file"

---

### 💾 Drive ও Folder খোলা

**বাংলায়:**
- "ডি ড্রাইভ খোলো"
- "সি ড্রাইভ খোলো"
- "ডাউনলোড ফোল্ডার খোলো"
- "ডেস্কটপ খোলো"
- "ডকুমেন্ট খোলো"

**ইংরেজিতে:**
- "Open D drive"
- "Open C drive"
- "Open downloads"
- "Open desktop"
- "Open documents"

---

### 🌐 Web Search

**বাংলায়:**
- "পাইথন টিউটোরিয়াল খুঁজো"
- "গুগলে সার্চ করো AI"
- "ইউটিউব খোলো"
- "জিমেইল খোলো"

**ইংরেজিতে:**
- "Search Python tutorial"
- "Google AI"
- "Open YouTube"
- "Open Gmail"

---

### 🪟 Window Control

**বাংলায়:**
- "বন্ধ করো" / "এটা বন্ধ করো"
- "ছোট করো" (Minimize)
- "বড় করো" (Maximize)

**ইংরেজিতে:**
- "Close it"
- "Minimize window"
- "Maximize window"
- "Show desktop"

---

### 💬 কথোপকথন

**বাংলায়:**
- "হ্যালো জার্ভিস"
- "কেমন আছো?"
- "শুনতে পাচ্ছো আমার কথা?"
- "ধন্যবাদ"
- "বিদায়" / "থামো"

**ইংরেজিতে:**
- "Hello Jarvis"
- "How are you?"
- "Do you hear me?"
- "Thank you"
- "Bye" / "Exit"

---

## 🎯 Command Examples

### মিশ্র Command (Mixed)

তুমি বাংলা-ইংরেজি মিশিয়েও বলতে পারো:
- "দয়া করে ক্রোম খোলো" ✅
- "আমার ডি ড্রাইভ খোলো" ✅
- "Please ডেস্কটপ খোলো" ✅

Jarvis automatically বুঝে নেবে!

---

## 📊 Supported Bangla Words

### খোলা/বন্ধ করা
- খোলো, খোল, চালু করো, চালু কর → open
- বন্ধ করো, বন্ধ কর → close

### Applications
- ক্রোম, ক্রম → Chrome
- গুগল → Google
- নোটপ্যাড → Notepad
- ক্যালকুলেটর → Calculator
- ফাইল → File
- ফোল্ডার → Folder

### Drives & Folders
- ডি ড্রাইভ → D drive
- সি ড্রাইভ → C drive
- ডাউনলোড → Downloads
- ডকুমেন্ট → Documents
- ডেস্কটপ → Desktop

### Actions
- খুঁজো, খুজ, সার্চ → Search
- ছোট করো → Minimize
- বড় করো → Maximize

### Questions
- সময় → Time
- তারিখ → Date
- কেমন আছো → How are you
- শুনতে পাচ্ছো → Do you hear me

### Polite Words (Auto-removed)
- দয়া করে, প্লিজ, আমার

---

## 💡 Tips

1. **পরিষ্কার করে বলো** - খুব দ্রুত বলো না
2. **"🎤 Listening..." এর জন্য অপেক্ষা করো**
3. **Microphone working আছে কিনা check করো**
4. **Internet connection লাগবে** - speech recognition এর জন্য
5. **বাংলা বা ইংরেজি যেকোনোটাতে বলতে পারো** - Jarvis detect করবে

---

## 🔊 Language Detection

যখন তুমি বলবে, Jarvis automatically detect করবে:
- 🇧🇩 **Bangla detected** → বাংলায় reply করবে
- 🇺🇸 **English detected** → ইংরেজিতে reply করবে

---

## ⚙️ Language Settings Change

শুধু বাংলা বা শুধু ইংরেজি চাইলে `config.py` edit করো:

### শুধু বাংলা:
```python
LANGUAGE = "bn-BD"
```

### শুধু ইংরেজি:
```python
LANGUAGE = "en-US"
```

### দুটোই (Bilingual):
```python
LANGUAGE = "both"  # ✅ Default
```

---

## 🚀 Test Commands

### এখনই Try করো:

1. **"ডি ড্রাইভ খোলো"** → D drive খুলবে
2. **"সময় কত?"** → সময় বলবে
3. **"ক্রোম খোলো"** → Chrome খুলবে
4. **"কেমন আছো?"** → Jarvis reply দেবে
5. **"বন্ধ করো"** → Window close করবে
6. **"বিদায়"** → Program বন্ধ হবে

---

## 📝 Note

- Voice recognition এর জন্য internet লাগে
- Google Speech Recognition বাংলা ভালোভাবে support করে
- পরিষ্কার উচ্চারণ করলে ভালো result পাবে
- Background noise কম থাকলে ভালো

---

## 🎓 আরও Bangla Command Add করতে চাও?

`jarvis.py` file এর `clean_command()` method এ বাংলা শব্দ add করতে পারো:

```python
bangla_commands = {
    "তোমার_বাংলা_শব্দ": "english_equivalent",
}
```

---

**🇧🇩 এখন Jarvis সম্পূর্ণ বাংলা বুঝবে এবং বলবে!** 🎉

আরও help চাইলে `commands_reference.md` (ইংরেজি) দেখো।
