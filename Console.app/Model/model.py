import os

class FileModel:
    def __init__(self):
        self.telegram_folder = os.path.expanduser(r"~\\Downloads\\Telegram Desktop")
        self.sorted_folder = os.path.join(self.telegram_folder, "Sorted")

        self.categories = {
            "Music": [".mp3", ".wav", ".flac", ".m4a", ".ogg"],
            "Video": [".mp4", ".mkv", ".avi", ".mov", ".wmv"],
            "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"],
            "Documents": [".txt", ".doc", ".docx", ".pdf", ".rtf", ".odt", ".md"]
        }
