import tkinter as tk
from tkinter import Label, Button, Frame
import requests

def exchange_rate(view_result):
    request = requests.get('http://economia.awesomeapi.com.br/json/last/USD-BRL')
    request_dict = request.json()

    currency_code = request_dict['USDBRL']['code']
    currency_name = request_dict['USDBRL']['name']
    bid_price = request_dict['USDBRL']['bid']

    result_text = f'''
    {currency_code}
    {currency_name}
    Price: {bid_price}
    '''

    view_result.config(text=result_text)

def clean_result(view_result):
    view_result.config(text="")

def main():
    root = tk.Tk()

    ex_main = Frame(root)
    ex_main.master.title("Exchange Rate")
    ex_main.pack(padx=10, pady=10, fill=tk.BOTH, expand=1)

    populate_main(ex_main)

    root.mainloop()

def populate_main(ex_main):
    get_exchange_rate = Label(ex_main, text=" Click on the button below to see the Exchange Rate ")
    btn_search = Button(ex_main, text="Search", command=lambda: exchange_rate(view_result))
    btn_clean = Button(ex_main, text="Clean", command=lambda: clean_result(view_result))

    get_exchange_rate.grid(row=0, column=0, padx=0, pady=2)
    btn_search.grid(row=1, column=0, padx=3, pady=2)
    btn_clean.grid(row=2, column=0, padx=3, pady=2)

    view_result = Label(ex_main, text="")
    view_result.grid(row=3, column=0, padx=0, pady=0, sticky="s")

if __name__ == "__main__":
    main()
