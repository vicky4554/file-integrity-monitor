import os
import hashlib
import json
from datetime import datetime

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

# Logging
def write_log(message):
    with open(LOG_FILE, "a", encoding="utf-8") as log:
        log.write(f"{datetime.now()} - {message}\n")

# ✅ FIXED (NO DUPLICATE ALERTS)
def check_file(file_path, hashes):
    new_hash = generate_hash(file_path)
    old_hash = hashes.get(file_path)

    # Ignore same hash (prevents duplicate spam)
    if old_hash == new_hash:
        return None

    if old_hash and new_hash != old_hash:
        msg = f"Modified: {file_path}"
        write_log(msg)
        hashes[file_path] = new_hash
        return msg

    hashes[file_path] = new_hash
    return None

# New file
def new_file(file_path, hashes):
    msg = f"New File: {file_path}"
    write_log(msg)
    hashes[file_path] = generate_hash(file_path)
    return msg

# Deleted file
def deleted_file(file_path, hashes):
    msg = f"Deleted: {file_path}"
    write_log(msg)

    if file_path in hashes:
        del hashes[file_path]

    return msg