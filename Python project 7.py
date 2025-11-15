import tkinter as tk

root = tk.Tk()

lb = tk.Listbox(root)
lb.pack()

for item in ["Apple", "Banana", "Orange"]:
    lb.insert(tk.END, item)

root.mainloop()
