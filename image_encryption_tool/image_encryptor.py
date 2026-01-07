#!/usr/bin/env python3
"""
Image Encryption Tool using Pixel Manipulation
Cybersecurity Internship - Task 02
Student Project for RGPV - CY501
"""

import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import numpy as np
import os

class ImageEncryptionTool:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Encryption Tool - Pixel Manipulation")
        self.root.geometry("900x750")
        self.root.resizable(False, False)
        
        # Color scheme - Professional Dark Theme
        self.bg_color = "#1e293b"
        self.fg_color = "#f1f5f9"
        self.accent_color = "#3b82f6"
        self.success_color = "#10b981"
        self.error_color = "#ef4444"
        
        self.root.configure(bg=self.bg_color)
        
        # Variables
        self.original_image = None
        self.processed_image = None
        self.image_path = None
        
        self.create_widgets()
    
    def create_widgets(self):
        # Header
        header_frame = tk.Frame(self.root, bg=self.accent_color, height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame,
            text="🖼️ Image Encryption Tool",
            font=("Helvetica", 20, "bold"),
            bg=self.accent_color,
            fg="white"
        )
        title_label.pack(pady=10)
        
        # Main container
        main_frame = tk.Frame(self.root, bg=self.bg_color)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # File selection
        file_frame = tk.Frame(main_frame, bg=self.bg_color)
        file_frame.pack(fill=tk.X, pady=(0, 15))
        
        select_btn = tk.Button(
            file_frame, text="📁 Select Image", font=("Helvetica", 11, "bold"),
            bg=self.accent_color, fg="white", relief=tk.FLAT,
            padx=20, pady=10, cursor="hand2", command=self.load_image
        )
        select_btn.pack(side=tk.LEFT, padx=5)
        
        self.file_label = tk.Label(
            file_frame, text="No image selected", font=("Helvetica", 10),
            bg=self.bg_color, fg="#94a3b8"
        )
        self.file_label.pack(side=tk.LEFT, padx=10)
        
        # Method Selection
        method_frame = tk.Frame(main_frame, bg=self.bg_color)
        method_frame.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(method_frame, text="Method:", font=("Helvetica", 11, "bold"),
                 bg=self.bg_color, fg=self.fg_color).pack(side=tk.LEFT, padx=(0, 10))
        
        self.method_var = tk.StringVar(value="xor")
        methods = [("XOR", "xor"), ("Pixel Swap", "swap"), ("Math", "math"), ("RGB Shift", "rgb")]
        
        for text, value in methods:
            tk.Radiobutton(
                method_frame, text=text, variable=self.method_var, value=value,
                bg=self.bg_color, fg=self.fg_color, selectcolor="#334155"
            ).pack(side=tk.LEFT, padx=10)
        
        # Key Entry
        key_frame = tk.Frame(main_frame, bg=self.bg_color)
        key_frame.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(key_frame, text="Key (Numeric):", font=("Helvetica", 11, "bold"),
                 bg=self.bg_color, fg=self.fg_color).pack(side=tk.LEFT, padx=(0, 10))
        
        self.key_entry = tk.Entry(key_frame, font=("Courier", 11), width=15, bg="#334155", fg="white")
        self.key_entry.pack(side=tk.LEFT, ipady=5)
        self.key_entry.insert(0, "12345")
        
        # Buttons Action
        btn_action_frame = tk.Frame(main_frame, bg=self.bg_color)
        btn_action_frame.pack(fill=tk.X, pady=(0, 20))
        
        tk.Button(btn_action_frame, text="🔒 Encrypt", bg=self.success_color, fg="white", 
                  command=self.encrypt_image, width=15, pady=8).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_action_frame, text="🔓 Decrypt", bg=self.accent_color, fg="white", 
                  command=self.decrypt_image, width=15, pady=8).pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_action_frame, text="💾 Save", bg="#8b5cf6", fg="white", 
                  command=self.save_image, width=15, pady=8).pack(side=tk.LEFT, padx=5)
        
        # Image Preview Area
        display_frame = tk.Frame(main_frame, bg=self.bg_color)
        display_frame.pack(fill=tk.BOTH, expand=True)
        
        self.original_canvas = tk.Label(display_frame, text="Original Preview", bg="#334155", fg="#64748b")
        self.original_canvas.pack(side=tk.LEFT, expand=True, fill=tk.BOTH, padx=5)
        
        self.processed_canvas = tk.Label(display_frame, text="Processed Preview", bg="#334155", fg="#64748b")
        self.processed_canvas.pack(side=tk.LEFT, expand=True, fill=tk.BOTH, padx=5)

    # --- Core Logic ---

    def load_image(self):
        path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png *.jpg *.jpeg *.bmp")])
        if path:
            self.original_image = Image.open(path).convert('RGB')
            self.image_path = path
            self.file_label.config(text=os.path.basename(path))
            self.display_image(self.original_image, self.original_canvas)

    def display_image(self, img, canvas):
        img_copy = img.copy()
        img_copy.thumbnail((350, 350))
        photo = ImageTk.PhotoImage(img_copy)
        canvas.config(image=photo, text="")
        canvas.image = photo

    def get_key(self):
        try: return int(self.key_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Key must be a number")
            return None

    # --- Encryption Algorithms ---

    def xor_process(self, arr, key):
        return arr ^ (key % 256)

    def swap_process(self, arr, key, encrypt=True):
        shape = arr.shape
        flat = arr.reshape(-1, shape[-1]) if len(shape) == 3 else arr.reshape(-1)
        idx = np.arange(len(flat))
        np.random.seed(key)
        np.random.shuffle(idx)
        
        if encrypt:
            res = flat[idx]
        else:
            inv_idx = np.argsort(idx)
            res = flat[inv_idx]
        return res.reshape(shape)

    def math_process(self, arr, key, encrypt=True):
        val = (key % 255) + 1
        if encrypt:
            return ((arr.astype(np.int32) + val) % 256).astype(np.uint8)
        else:
            return ((arr.astype(np.int32) - val + 256) % 256).astype(np.uint8)

    def rgb_shift(self, arr, key, encrypt=True):
        shift = (key % 3) * (1 if encrypt else -1)
        return np.roll(arr, shift, axis=2)

    def process_handler(self, mode):
        if not self.original_image: return
        key = self.get_key()
        if key is None: return
        
        arr = np.array(self.original_image)
        method = self.method_var.get()
        
        if method == "xor": res = self.xor_process(arr, key)
        elif method == "swap": res = self.swap_process(arr, key, mode == "enc")
        elif method == "math": res = self.math_process(arr, key, mode == "enc")
        elif method == "rgb": res = self.rgb_shift(arr, key, mode == "enc")
        
        self.processed_image = Image.fromarray(res)
        self.display_image(self.processed_image, self.processed_canvas)
        messagebox.showinfo("Success", f"Action Complete!")

    def encrypt_image(self): self.process_handler("enc")
    def decrypt_image(self): self.process_handler("dec")

    def save_image(self):
        if not self.processed_image: return
        path = filedialog.asksaveasfilename(defaultextension=".png", 
                                           filetypes=[("PNG Files", "*.png")])
        if path:
            self.processed_image.save(path)
            messagebox.showinfo("Saved", "Image saved as PNG (Lossless).")

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageEncryptionTool(root)
    root.mainloop()