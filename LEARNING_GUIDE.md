# 🧠 Jarvis Self-Learning & Conversation Guide

## 🆕 নতুন Features:

### 1. **Self-Learning System** 🎓
Jarvis এখন নতুন commands শিখতে পারে!

#### কিভাবে কাজ করে:
1. তুমি যদি এমন কিছু বলো যা Jarvis জানে না
2. Jarvis জিজ্ঞাসা করবে: "Would you like to teach me?"
3. **"YES"** বললে Jarvis শিখতে চাইবে
4. তারপর বলো: **"Open [app name]"** বা **"Website [url]"**
5. পরের বার same command দিলে Jarvis automatically করবে!

#### Example:
```
You: "open netflix"
Jarvis: "I don't know how to do that yet. Would you like to teach me?"
You: "yes"
Jarvis: "What should I do? Say OPEN followed by app name, or WEBSITE followed by URL"
You: "website netflix.com"
Jarvis: "Got it! Next time you say 'open netflix', I'll open that website"

[Next time]
You: "open netflix"
Jarvis: "Opening website" → Netflix খুলে যাবে!
```

---

### 2. **Conversational Mode** 💬
Jarvis এর সাথে casual conversation করতে পারবে!

#### তুমি বলতে পারো:
**English:**
- "How are you?"
- "What's up?"
- "Are you busy?"
- "Tell me a joke"
- "You are awesome"
- "Good job"
- "Thank you"
- "Who are you?"
- "What can you do?"

**Bangla:**
- "কেমন আছো?"
- "তুমি কে?"
- "ধন্যবাদ"
- "হ্যালো"

#### Jarvis Reply দেবে:
```
You: "How are you?"
Jarvis: "I'm doing great! Thanks for asking. How about you?"

You: "You are cool"
Jarvis: "That's nice of you to say!"

You: "Thank you"
Jarvis: "You're welcome! Happy to help!"
```

---

### 3. **Silent Mode** 🔇
Jarvis শুধু কাজ করবে, কথা বলবে না

#### কিভাবে চালু করবে:
```
You: "silent mode on" / "silent on"
Jarvis: [Text only - কোনো voice নেই]

You: "silent mode off" / "silent off"
Jarvis: "Silent mode deactivated" [Voice আবার চালু]
```

**Use case:**
- Office এ কাজ করার সময়
- রাতে যখন quiet দরকার
- শুধু command execution চাইলে

---

### 4. **Conversation Mode Toggle** 💬
Casual conversation চালু/বন্ধ করতে পারবে

#### কিভাবে:
```
You: "conversation on"
Jarvis: "Conversation mode activated"

You: "conversation off"
Jarvis: "Conversation mode deactivated"
```

**বন্ধ থাকলে:** শুধু commands করবে, casual talk করবে না

---

## 🎯 Practical Examples

### Example 1: নতুন Website শেখানো
```
You: "open amazon"
Jarvis: "I don't know how to do that yet. Would you like to teach me?"
You: "yes teach me"
Jarvis: "What should I do? Say OPEN followed by app name, or WEBSITE followed by URL"
You: "website amazon.com"
Jarvis: "Understood! Next time you say 'open amazon', I'll open that website"

[Learned! পরের বার automatically খুলবে]
```

### Example 2: নতুন App শেখানো
```
You: "open spotify"
Jarvis: "I don't know how to do that yet. Would you like to teach me?"
You: "yes"
Jarvis: "What should I do?"
You: "open spotify"
Jarvis: "Got it! Next time you say 'open spotify', I'll open spotify"

[Spotify next time automatically open হবে]
```

### Example 3: Casual Conversation
```
You: "Hey Jarvis, how are you?"
Jarvis: "I'm doing great! Thanks for asking. How about you?"

You: "I'm good, thanks"
Jarvis: "Great to hear!"

You: "You are very helpful"
Jarvis: "That's what I'm here for!"
```

### Example 4: Silent Mode
```
You: "silent on"
[Text only: "🔇 Silent mode activated"]

You: "open chrome"
[Chrome খুলবে, কিন্তু কোনো voice নেই]

You: "what's the time?"
[Text only: "🤖 Jarvis: The time is 3:45 PM"]

You: "silent off"
Jarvis: [Voice] "Silent mode deactivated"
```

---

## 📚 Learned Commands Storage

Jarvis learned commands store করে **`learned_commands.py`** file এ:

```python
LEARNED_COMMANDS = {
    "open netflix": {"action": "open_website", "parameters": {"url": "https://netflix.com"}},
    "open spotify": {"action": "open_application", "parameters": {"app": "spotify"}},
    # আরো commands add হবে automatically
}
```

---

## ⚙️ Mode Settings

### Start হওয়ার সময় দেখাবে:
```
⚙️  Mode Settings:
   🔊 Silent Mode: OFF (type 'silent on/off' to toggle)
   💬 Conversation Mode: ON (type 'conversation on/off' to toggle)
```

### Change করার Commands:
- **`silent on`** → Voice বন্ধ
- **`silent off`** → Voice চালু
- **`conversation on`** → Casual talk চালু
- **`conversation off`** → শুধু commands

---

## 🎤 New Conversational Commands

### Questions You Can Ask:
- "Who are you?"
- "What is your name?"
- "What can you do?"
- "How are you?"
- "What's up?"
- "Are you busy?"
- "Tell me something interesting"
- "Tell me a joke"
- "Are you real?"
- "Can you help me?"

### Compliments:
- "You are smart"
- "You are cool"
- "I like you"
- "You are awesome"
- "You are helpful"
- "Good job"
- "Well done"

### Bangla Conversation:
- "কেমন আছো?" → "আমি ভালো আছি! তুমি কেমন আছো?"
- "হ্যালো" → "হ্যালো! কি সাহায্য করতে পারি?"
- "ধন্যবাদ" → "স্বাগতম! আরো কিছু লাগবে?"
- "তুমি কে" → "আমি জার্ভিস, তোমার পার্সোনাল এআই অ্যাসিস্ট্যান্ট।"

---

## 💡 Tips

1. **Teach Gradually:** একটা একটা করে নতুন command শেখাও
2. **Test After Teaching:** শেখানোর পর test করে দেখো
3. **Use Silent Mode:** যখন voice দরকার নেই
4. **Have Fun:** Casual conversation enjoy করো!
5. **Bangla Works Too:** বাংলায়ও conversation করতে পারো

---

## 🚀 এখন Test করো!

```bash
python jarvis.py
```

### Try These:
1. **"How are you?"** → Conversation
2. **"silent on"** → Silent mode activate
3. **"open reddit"** → Jarvis শিখতে চাইবে
4. **"You are awesome"** → Compliment response
5. **"কেমন আছো?"** → Bangla conversation

---

## 📊 Summary

| Feature | Command | Result |
|---------|---------|--------|
| **Learn New** | Say unknown command → "yes" | Jarvis শিখবে |
| **Silent Mode** | "silent on/off" | Voice on/off |
| **Conversation** | "conversation on/off" | Casual talk toggle |
| **Chat** | "How are you?" | Friendly response |
| **Compliment** | "Good job" | "Thank you!" |

---

**🎉 Jarvis এখন তোমার সাথে normally কথা বলতে পারে এবং নতুন জিনিস শিখতে পারে!**
