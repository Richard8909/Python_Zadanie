import tkinter as tk
import random
from tkinter import font


root = tk.Tk()
root.title("Kumulatívny súčet")
root.geometry("700x850")


COLORS = {
    'bg': '#f0f0f0',
    'text_bg': 'white',
    'canvas_bg': 'white',
    'line': '#4A90E2',
    'point': '#E74C3C',
    'grid': '#e0e0e0',
    'text': '#333333',
    'scale': '#666666'
}

# Nastavenie pozadia okna
root.configure(bg=COLORS['bg'])

# Vytvorenie štýlových fontov
title_font = font.Font(family='Arial', size=12, weight='bold')
label_font = font.Font(family='Arial', size=10)

# Globálne premenné na uchovanie čísel
numbers = []
cumulative = []


# Funkcia na vytvorenie mierky
def create_scale(canvas_width, canvas_height, max_val, count, is_cumulative):
    canvas.delete("all")

    # Rozmery a padding
    pad_left = 50
    pad_right = 20
    pad_top = 30
    pad_bottom = 40

    draw_width = canvas_width - pad_left - pad_right
    draw_height = canvas_height - pad_top - pad_bottom

    # Vykreslenie mriežky
    for i in range(6):
        y = pad_top + i * (draw_height / 5)
        canvas.create_line(pad_left, y, canvas_width - pad_right, y,
                           fill=COLORS['grid'], dash=(2, 2))
        value = max_val * (1 - i / 5)
        canvas.create_text(pad_left - 10, y, text=f"{value:.0f}",
                           anchor="e", fill=COLORS['scale'], font=('Arial', 8))

    # Označenie osi Y
    canvas.create_text(pad_left - 30, pad_top + draw_height / 2, text="Hodnota",
                       angle=90, anchor="center", fill=COLORS['scale'], font=('Arial', 9, 'bold'))

    # Označenie osi X
    if count > 0:
        step = max(1, count // 10)
        for i in range(0, count, step):
            if i < count:
                x = pad_left + i * (draw_width / max(1, count - 1))
                canvas.create_line(x, canvas_height - pad_bottom, x,
                                   canvas_height - pad_bottom + 5, fill=COLORS['scale'])
                canvas.create_text(x, canvas_height - pad_bottom + 15,
                                   text=f"{i + 1}", anchor="n", fill=COLORS['scale'], font=('Arial', 8))

    canvas.create_text(canvas_width // 2, canvas_height - 10, text="Poradové číslo",
                       anchor="n", fill=COLORS['scale'], font=('Arial', 9, 'bold'))

    # Názov grafu
    title = "KUMULATÍVNY SÚČET" if is_cumulative else "NÁHODNÉ ČÍSLA"
    canvas.create_text(canvas_width // 2, 10, text=title,
                       anchor="n", fill=COLORS['text'], font=('Arial', 11, 'bold'))

    return pad_left, pad_right, pad_top, pad_bottom, draw_width, draw_height


# Gen cisiel
def generate():
    global numbers, cumulative
    try:
        n = int(entry_n.get())
        if n <= 0 or n > 1000:
            text.delete("1.0", tk.END)
            text.insert(tk.END, "Prosím, zadajte číslo medzi 1 a 1000")
            return
    except:
        text.delete("1.0", tk.END)
        text.insert(tk.END, "Neplatný vstup. Zadajte celé číslo.")
        return

    numbers = [random.randint(1, 100) for _ in range(n)]
    cumulative = []
    total = 0
    for num in numbers:
        total += num
        cumulative.append(total)
    show()


# Funkcia pre zobrazenie
def show():
    text.delete("1.0", tk.END)

    # Zobrazenie čísel v textovom poli
    if show_cum_var.get() and cumulative:
        arr = cumulative
        color_tag = "cumulative"
    else:
        arr = numbers
        color_tag = "numbers"

    for i, val in enumerate(arr, 1):
        text.insert(tk.END, f"{i:3}: {val:4}\n")

    # Konfigurácia tagov pre farby
    text.tag_configure("numbers", foreground=COLORS['line'])
    text.tag_configure("cumulative", foreground=COLORS['point'])

    # Vykreslenie grafu
    canvas.delete("all")

    if not arr:
        canvas.create_text(canvas.winfo_width() // 2, canvas.winfo_height() // 2,
                           text="Žiadne dáta na zobrazenie", fill=COLORS['text'])
        return

    # Získanie rozmerov canvasu
    canvas_width = canvas.winfo_width()
    canvas_height = canvas.winfo_height()

    if canvas_width <= 1 or canvas_height <= 1:
        return

    max_val = max(arr)
    count = len(arr)
    is_cumulative = show_cum_var.get()

    # Vytvorenie mierky
    pad_left, pad_right, pad_top, pad_bottom, draw_width, draw_height = create_scale(
        canvas_width, canvas_height, max_val, count, is_cumulative)

    # Vykreslenie čiaroveho grafu
    prev_x = prev_y = None
    for i, val in enumerate(arr):
        x = pad_left + i * (draw_width / max(1, count - 1))
        y = pad_top + draw_height - (val / max_val) * draw_height

        # Bod
        point_color = COLORS['point'] if is_cumulative else COLORS['line']
        canvas.create_oval(x - 4, y - 4, x + 4, y + 4, fill=point_color, outline=point_color)

        # Hodnota nad bodom
        canvas.create_text(x, y - 15, text=str(val), anchor="s",
                           fill=point_color, font=('Arial', 8, 'bold'))

        # Spojnica bodov
        if prev_x is not None:
            line_color = COLORS['point'] if is_cumulative else COLORS['line']
            canvas.create_line(prev_x, prev_y, x, y, fill=line_color, width=2)

        prev_x, prev_y = x, y


# Aktualizácia zobrazenia okna
def on_resize(event):
    show()


# Hlavný rámec pre ovládacie prvky
control_frame = tk.Frame(root, bg=COLORS['bg'], pady=10)
control_frame.pack(fill="x")

# Vstup pre počet čísel
tk.Label(control_frame, text="Zadaj počet čísel:",
         bg=COLORS['bg'], font=label_font).pack(side="left", padx=(10, 5))
entry_n = tk.Entry(control_frame, width=10, font=label_font)
entry_n.pack(side="left", padx=(0, 20))
entry_n.insert(0, "10")

# Check box pre kumulatívny súčet
show_cum_var = tk.BooleanVar()
cum_check = tk.Checkbutton(control_frame, text="Zobraziť kumulatívne súčty",
                           variable=show_cum_var, bg=COLORS['bg'],
                           font=label_font, command=show)
cum_check.pack(side="left", padx=(0, 20))

# Tlačidlo generovať
generate_btn = tk.Button(control_frame, text="Generovať nové čísla",
                         command=generate, bg=COLORS['line'], fg='white',
                         font=label_font, padx=15, pady=5)
generate_btn.pack(side="left")

# Informačný popis hore nad textovým polom
info_frame = tk.Frame(root, bg=COLORS['bg'], pady=5)
info_frame.pack(fill="x")
tk.Label(info_frame, text="Čísla: modré | Kumulatívny súčet: červené",
         bg=COLORS['bg'], font=('Arial', 9), fg=COLORS['text']).pack()

# Textové pole na zobrazenie čísel
text_frame = tk.Frame(root)
text_frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))

text = tk.Text(text_frame, height=8, font=('Courier', 10),
               bg=COLORS['text_bg'], relief=tk.GROOVE, bd=2)
text.pack(fill="both", expand=True)

# Rámec pre graf
graph_frame = tk.Frame(root, bg=COLORS['bg'])
graph_frame.pack(fill="both", expand=True, padx=10, pady=10)

# Pozadie graf
canvas = tk.Canvas(graph_frame, bg=COLORS['canvas_bg'],
                   relief=tk.RIDGE, bd=2, highlightthickness=0)
canvas.pack(fill="both", expand=True)

# Bindovanie eventov
canvas.bind('<Configure>', on_resize)


# Nastavenie prepínača
def on_cumulative_change(*args):
    show()


show_cum_var.trace_add('write', on_cumulative_change)

generate()

root.mainloop()