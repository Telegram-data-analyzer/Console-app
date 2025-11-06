import os
import shutil
from Model.model import FileModel
from View.view import ConsoleView

class Controller:
    def __init__(self):
        self.model = FileModel()
        self.view = ConsoleView()

    def run(self):
        self.view.show_header()
        self.create_folders()
        total = self.sort_files()
        self.view.show_footer(total)

    def create_folders(self):
        for folder in self.model.categories:
            os.makedirs(os.path.join(self.model.sorted_folder, folder), exist_ok=True)

    def sort_files(self):
        files = os.listdir(self.model.telegram_folder)
        count = 0

        for file in files:
            path = os.path.join(self.model.telegram_folder, file)
            if os.path.isfile(path):
                ext = os.path.splitext(file)[1].lower()
                moved = False
                for folder, extensions in self.model.categories.items():
                    if ext in extensions:
                        dest = os.path.join(self.model.sorted_folder, folder, file)
                        shutil.move(path, dest)
                        self.view.show_message(f">> Moved: {file} -> {folder} . . .")
                        moved = True
                        count += 1
                        break

                if not moved:
                    self.view.show_message(f">> Skipped: {file} . . .")
        return count
