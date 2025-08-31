import tkinter as tk
from booking import BookingPage
from reservations import ReservationsPage

class HomePage:
    def __init__(self, root):
        self.root = root
        self.show()

    def _clear(self):
        for w in self.root.winfo_children():
            w.destroy()

    def show(self):
        self._clear()
        tk.Label(self.root, text="Welcome to Flight Reservation App", font=("Arial", 18, "bold")).pack(pady=24)

        btnw = 26
        tk.Button(self.root, text="✈️  Book Flight", width=btnw,
                  command=lambda: BookingPage(self.root, self.show)).pack(pady=8)
        tk.Button(self.root, text="📋  View Reservations", width=btnw,
                  command=lambda: ReservationsPage(self.root, self.show)).pack(pady=8)

        tk.Label(self.root, text="Tip: استخدم View لعرض/تعديل/حذف الحجوزات.", fg="#555").pack(pady=18)
