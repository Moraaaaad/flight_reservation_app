import tkinter as tk
from tkinter import messagebox, ttk
from database import get_all_reservations
from edit_reservation import EditReservationPage

class ReservationsPage:
    def __init__(self, root, go_back_callback):
        self.root = root
        self.go_back = go_back_callback
        self.tree = None
        self.show()

    def _clear(self):
        for w in self.root.winfo_children():
            w.destroy()

    def _load(self):
        self.tree.delete(*self.tree.get_children())
        for row in get_all_reservations():
            self.tree.insert("", tk.END, values=row)

    def show(self):
        self._clear()
        tk.Label(self.root, text="Reservations", font=("Arial", 16, "bold")).pack(pady=10)

        cols = ("id", "name", "flight_number", "departure", "destination", "date", "seat_number")
        self.tree = ttk.Treeview(self.root, columns=cols, show="headings", height=12)
        for c in cols:
            self.tree.heading(c, text=c)
            self.tree.column(c, width=100 if c != "name" else 140, anchor="center")
        self.tree.pack(padx=10, pady=8, fill="both", expand=True)

        self._load()

        btns = tk.Frame(self.root)
        btns.pack(pady=8)
        tk.Button(btns, text="Edit Selected", width=16, command=self._edit_selected).pack(side="left", padx=6)
        tk.Button(btns, text="Refresh", width=12, command=self._load).pack(side="left", padx=6)
        tk.Button(btns, text="Back", width=12, command=self.go_back).pack(side="left", padx=6)

    def _edit_selected(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Select", "Please select a reservation first.")
            return
        res_id = self.tree.item(sel[0])["values"][0]
        # بعد الانتهاء من التعديل أو الحذف نرجع لنفس الصفحة مع تحديث القائمة
        EditReservationPage(self.root, res_id, self.show)

