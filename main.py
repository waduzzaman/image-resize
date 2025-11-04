from tkinter import *
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

def open_image():
    global img, img_path, tk_img
    img_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp *.gif")]
    )
    if img_path:
        img = Image.open(img_path)
        tk_img = ImageTk.PhotoImage(img.resize((250, 250)))  # preview size
        canvas.create_image(0, 0, anchor=NW, image=tk_img)

def resize_image():
    if not img_path:
        messagebox.showerror("Error", "Please select an image first.")
        return

    try:
        new_width = int(width_entry.get())
        new_height = int(height_entry.get())
        resized = img.resize((new_width, new_height))
        save_path = filedialog.asksaveasfilename(
            defaultextension=".jpg",
            filetypes=[("JPEG", "*.jpg"), ("PNG", "*.png"), ("All files", "*.*")]
        )
        if save_path:
            resized.save(save_path)
            messagebox.showinfo("Success", "Image resized and saved successfully!")
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numeric dimensions.")

root = Tk()
root.title("Photo Resizer App")
root.geometry("400x500")

Label(root, text="Simple Photo Resizer", font=("Arial", 16)).pack(pady=10)

canvas = Canvas(root, width=250, height=250, bg="gray90")
canvas.pack()

Button(root, text="Open Image", command=open_image).pack(pady=10)

frame = Frame(root)
frame.pack(pady=10)
Label(frame, text="Width:").grid(row=0, column=0)
width_entry = Entry(frame, width=10)
width_entry.grid(row=0, column=1, padx=5)
Label(frame, text="Height:").grid(row=0, column=2)
height_entry = Entry(frame, width=10)
height_entry.grid(row=0, column=3, padx=5)

Button(root, text="Resize & Save", command=resize_image).pack(pady=10)

root.mainloop()
