import tkinter as tk


# اضافه کردن کار جدید با یک مربع خالی
def add_task():
    task = entry.get().strip()
    if task != "":
        task_list.insert(tk.END, "☐ " + task)
        entry.delete(0, tk.END)


# تیک زدن یا برداشتن تیک کار انتخابی
def toggle_task():
    selected = task_list.curselection()
    if selected:
        index = selected[0]
        task = task_list.get(index)

        # دو کاراکتر اول، علامت و فاصله هستند
        if task.startswith("☐"):
            task = "☑ " + task[2:]
        else:
            task = "☐ " + task[2:]

        task_list.delete(index)
        task_list.insert(index, task)
        task_list.selection_set(index)


# حذف کار انتخابی
def delete_task():
    selected = task_list.curselection()
    if selected:
        task_list.delete(selected[0])


# ساخت پنجره و تعیین اندازه نوشته‌ها
window = tk.Tk()
window.title("فهرست کارها")
window.geometry("500x550")
font = ("Tahoma", 15)

entry = tk.Entry(window, font=font, justify="right")
entry.pack(fill="x", padx=20, pady=15)

add_button = tk.Button(window, text="اضافه کردن", font=font, command=add_task)
add_button.pack()

# با بزرگ شدن پنجره، فهرست هم بزرگ می‌شود
task_list = tk.Listbox(window, font=font, justify="right", height=8)
task_list.pack(fill="both", expand=True, padx=20, pady=15)

check_button = tk.Button(window, text="تیک زدن / برداشتن تیک", font=font, command=toggle_task)
check_button.pack()

delete_button = tk.Button(window, text="حذف کار انتخابی", font=font, command=delete_task)
delete_button.pack(pady=10)

window.mainloop()
