# A Simple Image Slideshow (ASIS)
# Created for PFDA Final Project

import os
import tkinter as tk
from PIL import Image, ImageTk

class play_slideshow:
    def __init__(self, root, folder_name, delay_secs, effect):
        self.root = root
        self.delay_ms = int(delay_secs * 1000)
        self.effect = effect
        self.index = 0
        self.photo = None
        self.label = tk.Label(root)
        self.label.pack()
        self.images = self.sort_images(folder_name)
        if self.images:
            self.open_images()

    def sort_images(self, folder_name):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        folder_path = os.path.join(base_dir, folder_name)
        # Detects .PNG, .JPG, and .JPEG image formats
        image_format = (".png", ".jpg", ".jpeg")
        files = sorted(os.listdir(folder_path))
        return [os.path.join(folder_path, f) for f in files if f.lower().endswith(image_format)]

    def open_images(self):
        img_path = self.images[self.index]
        with Image.open(img_path) as img:
            # Opens the app in 1920 x 1080 resolution
            img.thumbnail((1920, 1080))
            # user inputs "1" for horizontal flip
            if self.effect == 1:
                img = img.transpose(Image.FLIP_LEFT_RIGHT)
            # User inputs "2" for grayscale
            elif self.effect == 2:
                img = img.convert("L")

            self.photo = ImageTk.PhotoImage(img)
            self.label.config(image=self.photo)

        self.index = (self.index + 1) % len(self.images)
        self.root.after(self.delay_ms, self.open_images)

    def method_n(self):
        pass


def main():
    # Ask for folder name
    folder_name = input("Enter folder name containing .png, .jpg, or .jpeg (on same directory as program): ").strip()
    # Ask for interval in seconds
    image_interval = float(input("How many seconds (s) for delay in-between each picture?: ").strip())
    # Ask for effect
    effect = int(input("What effect? Input 0 = nothing | 1 = horizontal flip | 2 for grayscale: ").strip())

    root = tk.Tk()
    root.title("A Simple Image Slideshow | ASIS")
    play_slideshow(root, folder_name, image_interval, effect)
    root.mainloop()

if __name__ == "__main__":
    main()
