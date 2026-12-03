import tkinter as tk
import calendar

def show():
    try:
        year = int(entry.get())
        output.config(text=calendar.calendar(year))
    except:
        output.config(text="Enter a valid year!")

root = tk.Tk()
root.title("Calendar")
root.geometry("700x600")

tk.Label(root,text="ISMART CALENDAR",font=("Arial",20,"bold")).pack(pady=20)

entry = tk.Entry(root,font=("Arial",16))
entry.pack()

tk.Button(root,text="GENERATE",command=show,font=("Arial",13,"bold")).pack(pady=15)

output = tk.Label(root,font=("Courie",9),justify="left")

output.pack()

root.mainloop()
