import tkinter as tk
from tkinter import messagebox
from database import get_reservation_by_id, update_reservation, delete_reservation

class EditReservationPage:
    def __init__(self, root, res_id, go_back_callback):
        self.root = root
        self.res_id = int(res_id)
        self.go_back = go_back_callback
        self.entries = {}
        self.show()

    def _clear(self):
        for w in self.root.winfo_children():
            w.destroy()

    def show(self):
        self._clear()
        data = get_reservation_by_id(self.res_id)
        if not data:
            messagebox.showerror("Not Found", "Reservation not found.")
            self.go_back()
            return

        tk.Label(self.root, text=f"Edit Reservation (ID: {self.res_id})", font=("Arial", 16, "bold")).pack(pady=12)

        labels = ["Name", "Flight Number", "Departure", "Destination", "Date (YYYY-MM-DD)", "Seat Number"]
        keys   = ["name", "flight_number", "departure", "destination", "date", "seat_number"]
        values = list(data)[1:]  # نتجاهل id

        form = tk.Frame(self.root)
        form.pack(pady=6)

        for label, key, value in zip(labels, keys, values):
            row = tk.Frame(form)
            row.pack(fill="x", padx=10, pady=4)
            tk.Label(row, text=label, width=18, anchor="w").pack(side="left")
            e = tk.Entry(row)
            e.insert(0, str(value))
            e.pack(side="left", fill="x", expand=True)
            self.entries[key] = e

        btns = tk.Frame(self.root)
        btns.pack(pady=12)
        tk.Button(btns, text="Update", width=14, command=self._update).pack(side="left", padx=6)
        tk.Button(btns, text="Delete", width=14, command=self._delete).pack(side="left", padx=6)
        tk.Button(btns, text="Back", width=10, command=self.go_back).pack(side="left", padx=6)

    def _update(self):
        vals = {k: self.entries[k].get().strip() for k in self.entries}
        if not all(vals.values()):
            messagebox.showwarning("Missing", "Please fill all fields.")
            return
        try:
            update_reservation(
                self.res_id,
                vals["name"], vals["flight_number"], vals["departure"],
                vals["destination"], vals["date"], vals["seat_number"]
            )
            messagebox.showinfo("Updated", "Reservation updated successfully.")
            self.go_back()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to update.\n{e}")

    def _delete(self):
        if not messagebox.askyesno("Confirm", "Delete this reservation?"):
            return
        try:
            delete_reservation(self.res_id)
            messagebox.showinfo("Deleted", "Reservation deleted.")
            self.go_back()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to delete.\n{e}")
