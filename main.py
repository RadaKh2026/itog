import tkinter as tk
from tkinter import ttk, messagebox
import json
from datetime import datetime

# Глобальные переменные
trainings = []
tree = None

def load_data():
    global trainings
    try:
        with open("trainings.json", "r", encoding="utf-8") as f:
            trainings = json.load(f)
    except FileNotFoundError:
        trainings = []

def save_data():
    with open("trainings.json", "w", encoding="utf-8") as f:
        json.dump(trainings, f, ensure_ascii=False)

def update_tree(filtered=None):
    for i in tree.get_children():
        tree.delete(i)
    data = filtered if filtered is not None else trainings
    for t in data:
        tree.insert("", "end", values=(t["date"], t["type"], t["duration"]))

def add_training():
    date = date_entry.get()
    tr_type = type_entry.get()
    duration = duration_entry.get()

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        messagebox.showerror("Ошибка", "Дата в формате ГГГГ-ММ-ДД")
        return

    if not duration.isdigit() or int(duration) <= 0:
        messagebox.showerror("Ошибка", "Длительность — положительное число")
        return

    training = {"date": date, "type": tr_type, "duration": int(duration)}
    trainings.append(training)
    update_tree()
    save_data()

def filter_trainings():
    tr_type = filter_type.get()
    filtered = trainings if tr_type == "Все" else [t for t in trainings if t["type"] == tr_type]
    update_tree(filtered)

# --- Создание окна ---
root = tk.Tk()
root.title("Training Planner")
load_data()

# --- Поля ввода ---
ttk.Label(root, text="Дата (ГГГГ-ММ-ДД):").grid(row=0, column=0, padx=5, pady=5)
date_entry = ttk.Entry(root)
date_entry.grid(row=0, column=1, padx=5, pady=5)

ttk.Label(root, text="Тип тренировки:").grid(row=1, column=0, padx=5, pady=5)
type_entry = ttk.Entry(root)
type_entry.grid(row=1, column=1, padx=5, pady=5)

ttk.Label(root, text="Длительность (мин):").grid(row=2, column=0, padx=5, pady=5)
duration_entry = ttk.Entry(root)
duration_entry.grid(row=2, column=1, padx=5, pady=5)

# --- Кнопка ---
ttk.Button(root, text="Добавить тренировку", command=add_training).grid(row=3, column=0, columnspan=2, pady=10)

# --- Таблица ---
tree = ttk.Treeview(root, columns=("date", "type", "duration"), show='headings')
tree.heading("date", text="Дата")
tree.heading("type", text="Тип")
tree.heading("duration", text="Длительность")
tree.grid(row=4, column=0, columnspan=2, padx=5, pady=5)
update_tree()

# --- Фильтр ---
ttk.Label(root, text="Фильтр по типу:").grid(row=5, column=0, padx=5, pady=5)
filter_type = ttk.Combobox(root, values=["Все"] + list(set([t["type"] for t in trainings])))
filter_type.set("Все")
filter_type.grid(row=5, column=1, padx=5, pady=5)
ttk.Button(root, text="Фильтровать", command=filter_trainings).grid(row=6, column=0, columnspan=2, pady=5)

root.mainloop()