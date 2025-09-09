import tkinter as tk

from input_validation import is_float

KM_RATIO = 1.609344

FONT_FORMAT = ("Comic Sans MS", 14, "normal")
ENTRY_WIDTH = 18

X_PADDING = 20
Y_PADDING = 10

WINDOW_TITLE = "Miles Converter"

root = tk.Tk()
root.title(WINDOW_TITLE)
root.option_add("*Font", FONT_FORMAT)

root.config(padx=X_PADDING, pady=Y_PADDING)

miles_fr = tk.Frame(root, borderwidth=2, relief=tk.SUNKEN)
miles_entry = tk.Entry(miles_fr, width=ENTRY_WIDTH, borderwidth=8, relief=tk.FLAT)
miles_entry.insert(0, "Type here")

miles_un_lbl = tk.Label(root, text="miles")

miles_fr.grid(row=0, column=1, sticky=tk.E, padx=X_PADDING)
miles_entry.grid(row=0, column=1, sticky=tk.E)
miles_un_lbl.grid(row=0, column=2, sticky=tk.W)


km_desc_lbl = tk.Label(root, text="Distance in kilometers", padx=X_PADDING)
km_lbl = tk.Label(root, text="0", padx=X_PADDING)
km_un_lbl = tk.Label(root, text="km", fg="blue")

km_desc_lbl.grid(row=1, column=0, sticky=tk.E, pady=Y_PADDING)
km_lbl.grid(row=1, column=1, sticky=tk.E)
km_un_lbl.grid(row=1, column=2, sticky=tk.W)


def convert_miles_km():
    if is_float(miles_entry.get()):
        dis_km = round(float(miles_entry.get()) * KM_RATIO, 2)
        km_lbl.config(text=f"{dis_km:.2f}", fg="blue")
    else:
        km_lbl.config(text="Please enter numbers only", fg="red")


btn = tk.Button(root, text="Calculate", command=convert_miles_km)
btn.grid(row=2, column=0, columnspan=3, sticky=tk.NSEW, padx=X_PADDING, pady=Y_PADDING)


root.mainloop()
