"""Your AI Therapist's Diagnosis — entry for make.fun.

Writes one line to /output/entry.txt.
"""
import os

# The diagnosis: too many tabs, reply-all anxiety, and feelings emailed at 2 AM.
TEXT = "Diagnosis: chronic tab-hoarding with acute reply-all anxiety. Prescription: close 47 tabs, breathe, and never email your feelings at 2 AM again."

def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

def main():
    write_entry()

if __name__ == "__main__":
    main()
