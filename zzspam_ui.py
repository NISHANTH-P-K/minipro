import tkinter as tk
from tkinter import messagebox
from datetime import datetime

class SpamDetector:
    def __init__(self):
        self.spam_words = ["win", "free", "prize", "money", "offer", "click", "urgent", "lottery"]

    def check_spam(self, msg):
        words = msg.lower().split()
        for word in words:
            if word in self.spam_words:
                return True
        return False

class SpamApp:
    def __init__(self, root):
        self.detector = SpamDetector()

        self.root = root
        self.root.title("Spam Message Detector")
        self.root.geometry("600x600")

        # Label
        self.label = tk.Label(root, text="Enter Message:", font=("Arial", 12))
        self.label.pack(pady=10)

        # Text Box
        self.text_box = tk.Text(root, height=5, width=40)
        self.text_box.pack()

        # Check Button
        self.check_btn = tk.Button(root, text="Check Spam", command=self.check_message)
        self.check_btn.pack(pady=10)

        # Result Label
        self.result_label = tk.Label(root, text="", font=("Arial", 12, "bold"))
        self.result_label.pack(pady=10)

    def check_message(self):
        msg = self.text_box.get("1.0", tk.END).strip()

        if not msg:
            messagebox.showerror("Error", "Message cannot be empty!")
            return

        if self.detector.check_spam(msg):
            self.result_label.config(text="Spam Message ❌", fg="red")
        else:
            self.result_label.config(text="Not Spam ✅", fg="green")

# Run App
root = tk.Tk()
app = SpamApp(root)
root.mainloop()