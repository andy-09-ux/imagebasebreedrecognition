import tkinter as tk
from tkinter import filedialog
from tkinterdnd2 import DND_FILES, TkinterDnD
from PIL import Image, ImageTk
import os
from backend import predict_breed   # Import AI function

def show_prediction(file_path):
    if file_path:
        breed = predict_breed(file_path)
        result_label.config(text=f"🐂 Predicted Breed: {breed}")

        img = Image.open(file_path)
        img.thumbnail((300, 300))
        img_tk = ImageTk.PhotoImage(img)
        image_label.config(image=img_tk)
        image_label.image = img_tk

def drop_file(event):
    file_path = event.data.strip("{}")  
    if os.path.isfile(file_path):
        show_prediction(file_path)

def upload_file():
    file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg;*.jpeg;*.png")])
    if file_path:
        show_prediction(file_path)

# GUI
root = TkinterDnD.Tk()
root.title("Cattle Breed Recognition")
root.geometry("500x650")
root.configure(bg="#f0f0f0")

title_label = tk.Label(root, text="🐄 Cattle Breed Recognition", font=("Arial", 18, "bold"), bg="#f0f0f0")
title_label.pack(pady=20)

upload_btn = tk.Button(root, text="📂 Upload Image", command=upload_file, font=("Arial", 12), bg="#4CAF50", fg="white", padx=10, pady=5)
upload_btn.pack(pady=10)

drop_area = tk.Label(root, text="⬇️ Or Drag & Drop Image Here ⬇️", font=("Arial", 14), bg="white", relief="solid", width=30, height=5)
drop_area.pack(pady=20)
drop_area.drop_target_register(DND_FILES)
drop_area.dnd_bind("<<Drop>>", drop_file)

result_label = tk.Label(root, text="Prediction will appear here", font=("Arial", 14), bg="#f0f0f0")
result_label.pack(pady=20)

image_label = tk.Label(root, bg="#f0f0f0")
image_label.pack(pady=10)

footer_label = tk.Label(root, text="Developed by Andy", font=("Arial", 10), bg="#f0f0f0", fg="gray")
footer_label.pack(side="bottom", pady=10)

root.mainloop()
