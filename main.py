import tkinter as tk
from database import create_table
from home import HomePage

def main():
    create_table()  # نضمن وجود الجدول
    root = tk.Tk()
    root.title("Flight Reservation App")
    root.geometry("700x480")
    HomePage(root)  # افتح الصفحة الرئيسية
    root.mainloop()

if __name__ == "__main__":
    main()
