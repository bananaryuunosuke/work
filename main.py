import tkinter as tk
from tkinter import filedialog
from pathlib import Path

root = tk.Tk()
root.title("FileShelf")

frame = tk.Frame(root)
frame.pack(fill="both", expand=True)

scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side="right", fill="y")

listbox = tk.Listbox(frame, width=80, yscrollcommand=scrollbar.set)
listbox.pack(side="left", fill="both", expand=True)

scrollbar.config(command=listbox.yview)


def open_folder():
    folder = filedialog.askdirectory(title="フォルダを選択")

    if not folder:
        return

    listbox.delete(0, tk.END)

    path = Path(folder)

    file_count = 0
    total_size = 0

    for file in path.iterdir():
        if file.is_file():
            size = file.stat().st_size
            total_size += size
            file_count += 1

            listbox.insert(
                tk.END,
                f"{file.name} ({round(size/1024/1024,2)} MB)"
            )

    listbox.insert(tk.END, "")
    listbox.insert(tk.END, "======================")
    listbox.insert(tk.END, f"ファイル数 : {file_count}")
    listbox.insert(tk.END, f"合計容量 : {round(total_size/1024/1024,2)} MB")


button = tk.Button(
    root,
    text="フォルダを開く",
    command=open_folder,
    height=2
)

button.pack(fill="x")

root.mainloop()