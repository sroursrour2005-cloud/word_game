import random

def word_game():
    words = ["تفاحة", "برمجة", "سيارة", "مدرسة", "كتاب"]
    word = random.choice(words)
    tries = 5
    guessed = False

    print("🎮 مرحباً بك في لعبة خمن الكلمة!")
    print("🔤 الكلمة مكونة من", len(word), "أحرف")

    while tries > 0 and not guessed:
        guess = input("🔠 أدخل الكلمة: ").strip()
        if guess == word:
            guessed = True
            print("🎉 أحسنت! لقد خمنت الكلمة بنجاح!")
        else:
            tries -= 1
            print(f"❌ خطأ! تبقى {tries} محاولة.")

    if not guessed:
        print(f"😢 انتهت المحاولات. الكلمة كانت: {word}")

    # دعم اختياري
    print("\n💰 أعجبتك اللعبة؟ ادعمني عبر:")
    print("🔗 https://buymeacoffee.com/yourusername")

if __name__ == "__main__":
    word_game()
