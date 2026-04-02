import tkinter as tk
from tkinter import messagebox, filedialog
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import threading

from fim_core import *
from auth import login
from email_alert import send_email_alert

class FIMHandler(FileSystemEventHandler):

    def __init__(self, log_box):
        self.hashes = load_hashes()
        self.log_box = log_box

    def log(self, message):
        self.log_box.insert(tk.END, message + "\n")
        self.log_box.see(tk.END)
        write_log(message)
        send_email_alert(message)

    def on_created(self, event):
        if event.is_directory:
            return
        msg = new_file(event.src_path, self.hashes)
        self.log(msg)
        save_hashes(self.hashes)

    def on_modified(self, event):
        if event.is_directory:
            return
        msg = check_file(event.src_path, self.hashes)
        if msg:
            self.log(msg)
        save_hashes(self.hashes)

    def on_deleted(self, event):
        if event.is_directory:
            return
        msg = deleted_file(event.src_path, self.hashes)
        self.log(msg)
        save_hashes(self.hashes)

# Start monitoring thread
def start_monitoring(log_box):
    def run():
        event_handler = FIMHandler(log_box)
        observer = Observer()
        observer.schedule(event_handler, FOLDER_PATH, recursive=True)
        observer.start()
    threading.Thread(target=run, daemon=True).start()

# Export logs
def export_logs():
    file = filedialog.asksaveasfilename(defaultextension=".txt")
    if file:
        with open("log.txt", "r", encoding="utf-8") as src:
            with open(file, "w", encoding="utf-8") as dest:
                dest.write(src.read())
        messagebox.showinfo("Success", "Logs exported!")

# Dashboard
def open_dashboard():
    root = tk.Tk()
    root.title("FIM Dashboard")
    root.geometry("700x500")
    root.configure(bg="#1e1e1e")

    tk.Label(root, text="File Integrity Monitor", fg="white", bg="#1e1e1e",
             font=("Arial", 18, "bold")).pack(pady=10)

    log_box = tk.Text(root, bg="#2d2d2d", fg="#00ff00", insertbackground="white")
    log_box.pack(expand=True, fill="both", padx=10, pady=10)

    btn_frame = tk.Frame(root, bg="#1e1e1e")
    btn_frame.pack(pady=10)

    tk.Button(btn_frame, text="Start Monitoring", bg="#007acc", fg="white",
              command=lambda: start_monitoring(log_box)).grid(row=0, column=0, padx=10)

    tk.Button(btn_frame, text="Export Logs", bg="#28a745", fg="white",
              command=export_logs).grid(row=0, column=1, padx=10)

    root.mainloop()

# Login UI
def login_screen():
    win = tk.Tk()
    win.title("Login")
    win.geometry("300x200")
    win.configure(bg="#1e1e1e")

    tk.Label(win, text="Username", bg="#1e1e1e", fg="white").pack(pady=5)
    user = tk.Entry(win)
    user.pack()

    tk.Label(win, text="Password", bg="#1e1e1e", fg="white").pack(pady=5)
    pwd = tk.Entry(win, show="*")
    pwd.pack()

    def check():
        if login(user.get(), pwd.get()):
            win.destroy()
            open_dashboard()
        else:
            messagebox.showerror("Error", "Invalid Login")

    tk.Button(win, text="Login", bg="#007acc", fg="white", command=check).pack(pady=10)

    win.mainloop()

if __name__ == "__main__":
    login_screen()