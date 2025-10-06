# ui.py
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from storage import Storage

class TodoAppUI:
    """Tkinter UI that talks to a Storage instance."""

    def __init__(self, root: tk.Tk, storage: Storage):
        self.root = root
        self.storage = storage
        self.root.title("To-Do List Manager")
        self.root.geometry("700x420")
        self.root.resizable(False, False)
        self._build_widgets()
        self.refresh_tasks()

    def _build_widgets(self):
        pad = 10
        frame = ttk.Frame(self.root, padding=pad)
        frame.pack(fill=tk.BOTH, expand=True)

        # Treeview for displaying tasks
        columns = ("id", "task", "status")
        self.tree = ttk.Treeview(frame, columns=columns, show="headings", height=14)
        self.tree.heading("id", text="ID")
        self.tree.heading("task", text="Task")
        self.tree.heading("status", text="Status")
        self.tree.column("id", width=60, anchor="center")
        self.tree.column("task", width=480, anchor="w")
        self.tree.column("status", width=100, anchor="center")
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=tk.LEFT, fill=tk.Y)

        # Buttons
        btn_frame = ttk.Frame(self.root, padding=(pad, 0, pad, pad))
        btn_frame.pack(fill=tk.X)

        btn_add = ttk.Button(btn_frame, text="Add Task", command=self.add_task)
        btn_refresh = ttk.Button(btn_frame, text="Refresh", command=self.refresh_tasks)
        btn_update = ttk.Button(btn_frame, text="Update Task", command=self.update_task)
        btn_done = ttk.Button(btn_frame, text="Mark Done", command=self.mark_done)
        btn_delete = ttk.Button(btn_frame, text="Delete Task", command=self.delete_task)
        btn_exit = ttk.Button(btn_frame, text="Exit", command=self.root.quit)

        for w in (btn_add, btn_refresh, btn_update, btn_done, btn_delete, btn_exit):
            w.pack(side=tk.LEFT, padx=6)

        # Double-click behavior: mark done
        self.tree.bind("<Double-1>", self._on_double_click)

    def refresh_tasks(self):
        # Clear tree
        for i in self.tree.get_children():
            self.tree.delete(i)
        # Insert fresh rows
        for t in self.storage.get_tasks():
            self.tree.insert("", tk.END, values=(t["id"], t["task"], t["status"]))

    def _get_selected_task_id(self):
        sel = self.tree.selection()
        if not sel:
            return None
        item = self.tree.item(sel[0])
        return int(item["values"][0])

    def add_task(self):
        desc = simpledialog.askstring("Add Task", "Enter task description:", parent=self.root)
        if desc is None:
            return
        try:
            self.storage.add_task(desc)
            self.refresh_tasks()
            messagebox.showinfo("Success", "Task added.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def update_task(self):
        task_id = self._get_selected_task_id()
        if task_id is None:
            messagebox.showwarning("Select Task", "Please select a task to update.")
            return
        # Prefill with current text
        item = self.tree.item(self.tree.selection()[0])
        current_desc = item["values"][1]
        new_desc = simpledialog.askstring("Update Task", "Edit description:", initialvalue=current_desc, parent=self.root)
        if new_desc is None:
            return
        try:
            self.storage.update_task(task_id, new_desc)
            self.refresh_tasks()
            messagebox.showinfo("Updated", "Task updated.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def mark_done(self):
        task_id = self._get_selected_task_id()
        if task_id is None:
            messagebox.showwarning("Select Task", "Please select a task to mark as done.")
            return
        try:
            self.storage.mark_done(task_id)
            self.refresh_tasks()
            messagebox.showinfo("Done", "Task marked as done.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def delete_task(self):
        task_id = self._get_selected_task_id()
        if task_id is None:
            messagebox.showwarning("Select Task", "Please select a task to delete.")
            return
        confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete the selected task?")
        if not confirm:
            return
        try:
            self.storage.delete_task(task_id)
            self.refresh_tasks()
            messagebox.showinfo("Deleted", "Task deleted.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def _on_double_click(self, event):
        item_id = self.tree.identify_row(event.y)
        if not item_id:
            return
        item = self.tree.item(item_id)
        task_id = int(item["values"][0])
        try:
            self.storage.mark_done(task_id)
            self.refresh_tasks()
        except Exception as e:
            messagebox.showerror("Error", str(e))
