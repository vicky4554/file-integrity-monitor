import os
import hashlib
import json
from datetime import datetime
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time

FOLDER_PATH = "monitor_folder"
HASH_DB = "hashes.json"
LOG_FILE = "log.txt"

# Generate hash
def generate_hash(file_path):
    hasher = hashlib.sha256()
    try:
        with open(file_path, 'rb') as f:
            while chunk := f.read(4096):
                hasher.update(chunk)
        return hasher.hexdigest()
    except:
        return None

# Load hashes
def load_hashes():
    if not os.path.exists(HASH_DB):
        return {}
    with open(HASH_DB, 'r') as f:
        return json.load(f)

# Save hashes
def save_hashes(hashes):
    with open(HASH_DB, 'w') as f:
        json.dump(hashes, f, indent=4)

# Log function
def write_log(message):
    with open(LOG_FILE, "a", encoding="utf-8") as log:
        log.write(f"{datetime.now()} - {message}\n")

# Event Handler
class FIMHandler(FileSystemEventHandler):

    def __init__(self):
        self.hashes = load_hashes()

    def on_modified(self, event):
        if event.is_directory:
            return

        file_path = event.src_path
        new_hash = generate_hash(file_path)
        old_hash = self.hashes.get(file_path)

        if old_hash and new_hash != old_hash:
            msg = f"✏️ Modified: {file_path}"
            print(msg)
            write_log(msg)

        self.hashes[file_path] = new_hash
        save_hashes(self.hashes)

    def on_created(self, event):
        if event.is_directory:
            return

        file_path = event.src_path
        new_hash = generate_hash(file_path)

        msg = f"➕ New File: {file_path}"
        print(msg)
        write_log(msg)

        self.hashes[file_path] = new_hash
        save_hashes(self.hashes)

    def on_deleted(self, event):
        if event.is_directory:
            return

        file_path = event.src_path

        msg = f"❌ Deleted: {file_path}"
        print(msg)
        write_log(msg)

        if file_path in self.hashes:
            del self.hashes[file_path]
            save_hashes(self.hashes)

# Main
if __name__ == "__main__":
    print("🚀 Real-Time File Monitoring Started...\n")

    event_handler = FIMHandler()
    observer = Observer()
    observer.schedule(event_handler, FOLDER_PATH, recursive=True)
    observer.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()

    observer.join()