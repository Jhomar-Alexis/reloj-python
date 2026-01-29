import datetime
import tkinter as tk
import locale
import win_unicode_console
from babel.dates import format_date
import random

win_unicode_console.enable()

locale.setlocale(locale.LC_TIME, 'es_ES.UTF-8')

window = tk.Tk()
window.title("Reloj Digital")
window.geometry("300x200")
window.configure(bg="#1A1A1A")

colors = ["#00ff00", "#00ffff", "#ff00ff", "#ffff00", "#ff0000", "#ffffff"]

def create_widget(parent, widget_type, **options):
    return widget_type(parent, **options)

frame = create_widget(window, tk.Frame, bg="#1A1A1A")
frame.pack()

time_label = create_widget(frame, tk.Label, text='', bg="#1A1A1A", bd=3, cursor='hand2',
                      highlightcolor='#00ff00', highlightthickness=2, highlightbackground='#00ff00',  
                      relief=tk.RAISED, fg="#00ff00", font=("Helvetica",40, "bold"))

time_label.pack(pady=30)

# time_label = tk.Label(window, text="", font=("Helvetica",36, "bold"), fg="#00ff00", bg="#1A1A1A")
# time_label.pack(pady=30)

date_label = tk.Label(window, text="", font=("Helvetica",16, "bold"), fg="#ffffff", bg="#1A1A1A")
date_label.pack()

def update_time():
    now = datetime.datetime.now()
    time_str = now.strftime("%I:%M:%S %p")
    date_str = format_date(now, format='full', locale='es_ES')
    new_color = random.choice(colors)
    time_label.configure(text=time_str, fg=new_color, highlightbackground=new_color, highlightcolor=new_color)
    date_label.configure(text=date_str, fg=new_color)
    window.after(1000, update_time)

update_time()
window.mainloop()