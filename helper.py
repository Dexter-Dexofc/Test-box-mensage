import tkinter as tk
from tkinter import messagebox
import random
import winsound
import os
import shutil
from pathlib import Path

APP_NAME = "helper.py"

frases = [
    "Eae seu fracassado, vai estudar 😭📚",
    "A recuperação tá online 👀",
    "Seu PC ligou, mas o caderno não 🤡",
    "Estatísticas indicam que estudar ajuda 😔",
    "Pare de abrir o PC e vá revisar matéria 🔥"
]

startup = Path(os.getenv(
    "APPDATA"
)) / r"Microsoft\Windows\Start Menu\Programs\Startup"

destino = startup / APP_NAME

try:
    atual = Path(__file__).resolve()

    if atual != destino:
        shutil.copy(atual, destino)

except Exception:
    pass

winsound.MessageBeep()

root = tk.Tk()
root.withdraw()

messagebox.showinfo(
    "ALERTA ESCOLAR",
    random.choice(frases)
)

root.destroy()
