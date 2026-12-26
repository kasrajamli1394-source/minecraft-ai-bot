def minecraft_ai(message):
    message = message.lower()

    if "سلام" in message:
        return "سلام ماینکرفت باز! ⛏️"

    elif "هروبراین" in message:
        return "هروبراین همیشه مراقبته... 👁️"

    elif "کریپر" in message:
        return "مواظب باش! کریپر نزدیکته! 💥"

    elif "الماس" in message:
        return "برای پیدا کردن الماس باید معدن بگردی! 💎"

    else:
        return "من دستیار هوشمند ماینکرفتم! 🤖"


print("Minecraft AI is ready!")
