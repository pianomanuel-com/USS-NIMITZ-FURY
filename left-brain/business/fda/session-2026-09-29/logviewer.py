import tkinter as tk
import os

LOG = os.path.expanduser("~/workspace/business/fda/session-2026-09-29/work.log")

root = tk.Tk()
root.title("Eve — unattended work log (screen recording for Robert)")
root.geometry("1280x800")

text = tk.Text(root, wrap="word", bg="#0d1117", fg="#c9d1d9",
               font=("Monospace", 13), padx=12, pady=12)
text.pack(fill="both", expand=True)

header = (
    "Eve unattended session — Tue 2026-09-29 (EDT)\n"
    "Task: FDA-style Class II (and below) risk documentation for care products\n"
    "DOCUMENTATION ONLY — nothing filed, no clearance claimed.\n"
    "This screen is being recorded for Robert's later review.\n"
    + "=" * 72 + "\n"
)
text.insert("end", header)

pos = os.path.getsize(LOG) if os.path.exists(LOG) else 0

def poll():
    global pos
    try:
        size = os.path.getsize(LOG)
        if size > pos:
            with open(LOG, "r") as f:
                f.seek(pos)
                text.insert("end", f.read())
                text.see("end")
            pos = size
    except FileNotFoundError:
        pass
    root.after(500, poll)

poll()
root.mainloop()
