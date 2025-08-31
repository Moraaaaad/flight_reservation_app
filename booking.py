import tkinter as tk
from tkinter import messagebox
from database import create_reservation

class BookingPage:
    def __init__(self, root, go_back_callback):
        self.root = root
        self.go_back = go_back_callback
        self.entries = {}
        self.show()

    def _clear(self):
        for w in self.root.winfo_children():
            w.destroy()

    def show(self):
        self._clear()
        tk.Label(self.root, text="Book a Flight", font=("Arial", 16, "bold")).pack(pady=12)

        form = tk.Frame(self.root)
        form.pack(pady=6)

        fields = [
            ("Name", "name"),
            ("Flight Number", "flight_number"),
            ("Departure", "departure"),
            ("Destination", "destination"),
            ("Date (YYYY-MM-DD)", "date"),
            ("Seat Number", "seat_number"),
        ]

        for label, key in fields:
            row = tk.Frame(form)
            row.pack(fill="x", padx=10, pady=4)
            tk.Label(row, text=label, width=18, anchor="w").pack(side="left")
            e = tk.Entry(row)
            e.pack(side="left", fill="x", expand=True)
            self.entries[key] = e

        btns = tk.Frame(self.root)
        btns.pack(pady=12)

        tk.Button(btns, text="Save Reservation", width=18, command=self._submit).pack(side="left", padx=6)
        tk.Button(btns, text="Back", width=12, command=self.go_back).pack(side="left", padx=6)

    def _submit(self):
        vals = {k: self.entries[k].get().strip() for k in self.entries}
        if not all(vals.values()):
            messagebox.showwarning("Missing", "Please fill all fields.")
            return
        try:
            create_reservation(
                vals["name"], vals["flight_number"], vals["departure"],
                vals["destination"], vals["date"], vals["seat_number"]
            )
            messagebox.showinfo("Success", "Reservation added successfully.")
            self.go_back()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save.\n{e}")
