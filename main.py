import random
import os
import time

symbols = ["🍒","🔔","7️⃣"]

def clear():

    os.system("cls" if os.name == "nt" else "clear")

def spin():

    return [random.choice(symbols) for _ in range(3)]

def slot_machine():
    score = 0
    while True:
        input("🎰 spin uchun Enterni bosing")

        for _ in range(10):
            clear()
            reels = spin()
            print(" | ".join(reels))
            time.sleep(0.1)

        clear()
        reels = spin()
        print(" | ".join(reels))

        if reels [0] == reels[1] == reels[2]:
            print("🎉 siz yutdingiz!!!!")
            score += 1
        else:
            print("😥 yutqazdingiz.")

        print(f"⭐️ jami ochko: {score}")

        again = input("yana o'ynaysizmi? (y/n): ").lower()
        if again != "y":
            break
if __name__ == "__main__":
    slot_machine()