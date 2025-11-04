import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import os

# ---------------------------
# APP CONFIG
# ---------------------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class PhotoResizerApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Photo Resizer Pro")
        self.geometry("700x600")
        self.resizable(False, False)

        # State variables
        self.image_paths = []
        self.img = None
        self.aspect_ratio = None

        # ---------------------------
        # UI COMPONENTS
        # ---------------------------
        self.title_label = ctk.CTkLabel(self, text="📸 Photo Resizer Pro", font=("Arial", 22, "bold"))
        self.title_label.pack(pady=10)

        # Image Preview
        self.preview_label = ctk.CTkLabel(self, text="Select one or multiple images to resize")
        self.preview_label.pack(pady=10)

        self.canvas = ctk.CTkCanvas(self, width=300, height=300, bg="#2b2b2b", highlightthickness=1, highlightbackground="#444")
        self.canvas.pack(pady=10)

        # Buttons
        self.btn_frame = ctk.CTkFrame(self)
        self.btn_frame.pack(pady=10)

        self.select_btn = ctk.CTkButton(self.btn_frame, text="Select Images", command=self.select_images)
        self.select_btn.grid(row=0, column=0, padx=10)

        self.save_btn = ctk.CTkButton(self.btn_frame, text="Resize & Save", command=self.resize_and_save)
        self.save_btn.grid(row=0, column=1, padx=10)

        # Resize Options
        self.opt_frame = ctk.CTkFrame(self)
        self.opt_frame.pack(pady=15)

        self.width_entry = ctk.CTkEntry(self.opt_frame, placeholder_text="Width")
        self.width_entry.grid(row=0, column=0, padx=5)

        self.height_entry = ctk.CTkEntry(self.opt_frame, placeholder_text="Height")
        self.height_entry.grid(row=0, column=1, padx=5)

        self.percent_entry = ctk.CTkEntry(self.opt_frame, placeholder_text="Scale %")
        self.percent_entry.grid(row=0, column=2, padx=5)

        self.aspect_check = ctk.CTkCheckBox(self.opt_frame, text="Maintain Aspect Ratio")
        self.aspect_check.grid(row=0, column=3, padx=10)

        # Output Format Option
        self.format_menu = ctk.CTkOptionMenu(self, values=["Same as Original", "JPEG", "PNG", "BMP", "GIF"])
        self.format_menu.set("Same as Original")
        self.format_menu.pack(pady=10)

        # Status label
        self.status_label = ctk.CTkLabel(self, text="", text_color="lightgreen")
        self.status_label.pack(pady=10)

    # ---------------------------
    # FUNCTIONS
    # ---------------------------

    def select_images(self):
        """Select single or multiple images"""
        paths = filedialog.askopenfilenames(filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp *.gif")])
        if paths:
            self.image_paths = list(paths)
            self.load_preview(self.image_paths[0])
            self.status_label.configure(text=f"{len(paths)} image(s) selected")

    def load_preview(self, path):
        """Display preview of first image"""
        img = Image.open(path)
        img.thumbnail((300, 300))
        self.tk_img = ImageTk.PhotoImage(img)
        self.canvas.delete("all")
        self.canvas.create_image(150, 150, image=self.tk_img)
        self.img = img
        self.aspect_ratio = img.width / img.height

    def resize_and_save(self):
        """Resize and save single or multiple images"""
        if not self.image_paths:
            messagebox.showerror("Error", "Please select image(s) first.")
            return

        width = self.width_entry.get()
        height = self.height_entry.get()
        percent = self.percent_entry.get()

        output_format = self.format_menu.get()
        aspect = self.aspect_check.get()

        save_dir = filedialog.askdirectory(title="Select Save Folder")
        if not save_dir:
            return

        for path in self.image_paths:
            img = Image.open(path)
            w, h = img.size

            # Calculate new dimensions
            if percent:
                try:
                    scale = int(percent) / 100
                    new_size = (int(w * scale), int(h * scale))
                except ValueError:
                    messagebox.showerror("Error", "Invalid scale percentage.")
                    return
            else:
                try:
                    new_w = int(width) if width else w
                    new_h = int(height) if height else h
                    if aspect and width and not height:
                        new_h = int(new_w / (w / h))
                    elif aspect and height and not width:
                        new_w = int(new_h * (w / h))
                    new_size = (new_w, new_h)
                except ValueError:
                    messagebox.showerror("Error", "Invalid dimensions.")
                    return

            resized = img.resize(new_size)

            # Determine format and save
            ext = os.path.splitext(path)[1].lower()
            base_name = os.path.basename(path)
            new_format = output_format if output_format != "Same as Original" else ext.replace(".", "").upper()
            if new_format == "JPG":
                new_format = "JPEG"

            new_name = os.path.splitext(base_name)[0] + f"_resized.{new_format.lower()}"
            save_path = os.path.join(save_dir, new_name)
            resized.save(save_path, new_format)

        self.status_label.configure(text=f"✅ {len(self.image_paths)} image(s) resized & saved!")

# ---------------------------
# RUN APP
# ---------------------------
if __name__ == "__main__":
    app = PhotoResizerApp()
    app.mainloop()
