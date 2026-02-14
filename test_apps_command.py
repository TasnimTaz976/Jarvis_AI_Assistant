# Quick test for "apps" command

def clean_command(command):
    """Test clean_command function"""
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
        
        # Settings
        "সেটিংস": "settings",
        "অ্যাপস": "apps",
        "অ্যাপ": "app",
        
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

# Test cases
test_commands = [
    "apps",
    "open apps",
    "apps e dhukho",
    "apps ঢুকো",
    "অ্যাপস",
    "অ্যাপস ঢুকো",
    "অ্যাপস এ ঢুকো",
    "apps settings",
    "apps দেখো",
]

print("\n" + "="*60)
print("🧪 Testing 'apps' Command Recognition")
print("="*60)

for cmd in test_commands:
    cleaned = clean_command(cmd.lower())
    print(f"\nInput:   '{cmd}'")
    print(f"Cleaned: '{cleaned}'")
    
    # Check if it would match
    would_match = False
    
    # Check 1: Would it match settings section?
    if any(word in cleaned for word in ["settings", "setting", "control panel", "preferences", "options"]) or \
       ("apps" in cleaned and "open" not in cleaned and len(cleaned.split()) <= 2):
        would_match = True
        if "apps" in cleaned and "open" not in cleaned:
            print("✅ Match: Direct apps opening (just 'apps')")
        else:
            print("✅ Match: Settings section")
    
    # Check 2: Would it match in open_settings()?
    elif "apps" in cleaned:
        would_match = True
        print("✅ Match: In open_settings() function")
    
    if not would_match:
        print("❌ No match - would fail!")

print("\n" + "="*60)
print("✨ Test Complete!")
print("="*60)
