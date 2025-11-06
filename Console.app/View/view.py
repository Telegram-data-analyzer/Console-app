class ConsoleView:
    def show_header(self):
        print("====== TELEGRAM DATA MANAGER ======")
        print("-----------------------------------")
        print(">> Sorting files from Telegram Desktop . . .")
    def show_message(self, message):
        print(message)
    def show_footer(self, count):
        print("-----------------------------------")
        print(f">> Done! Total files moved: {count} . . .")
        print("-----------------------------------")
        print("===================================\n")
