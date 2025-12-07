#Ibrahim Mohammed EL-BAZ
import tkinter as tk

root = tk.Tk()

root.title("My Simple GUI")


welcome_label = tk.Label(
    root, 
    text="Hello, Python GUI World!",
    font=('Arial', 16) 
)
welcome_label.pack(pady=50, padx=50) 

root.mainloop()