# Copyright 2020, Brigham Young University-Idaho. All rights reserved.

import math
import tkinter as tk
from tkinter import Frame, Label, Button
from number_entry import IntEntry, FloatEntry


def main():
    root = tk.Tk()
    
    frm_main = Frame(root)
    frm_main.master.title("Circle Radius")
    frm_main.pack(padx=4, pady=3, fill=tk.BOTH, expand=1)

    populate_main_window(frm_main)

    root.mainloop()

def populate_main_window(frm_main):

    ask_radius = Label(frm_main, text="Radius: ")
#entry  
    user_radius =IntEntry(frm_main, width=5 )
    txt_radius = Label(frm_main, width=5, anchor="s")
    btn_clear =  Button(frm_main, text="Clear")

#labels grids
    ask_radius.grid( row= 1, column = 0)
    user_radius.grid( row= 1, column = 1)
    btn_clear.grid( row=3, column=3, padx=3, pady=2)

    def calculate (event):
        
        try:
            c_r = user_radius.get()
            calculate_c_r = (math.pi * c_r ** 2)
            txt_radius.config(text=f"{c_r:.2f}")

        except ValueError:
        
            txt_radius.config(text="")

    def clear():
        """Clear all the inputs and outputs."""

        btn_clear.focus()
        txt_volume.config(text="")
        ent_width.focus()

if __name__ == "__main__":
    main()
