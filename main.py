# main.py
import tkinter as tk  
from storage import Storage
from ui import TodoAppUI

def main():
 storage = Storage(max_tasks=8)  # follow the PDF requirement
 root = tk.Tk()
 app = TodoAppUI(root, storage)
 root.mainloop()

if __name__ == "__main__":
    main()
