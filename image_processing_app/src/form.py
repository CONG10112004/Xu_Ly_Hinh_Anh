from tkinter import Tk, Label, Button, filedialog, messagebox
from image_utils import load_image, save_image
from color_conversion import rgb_to_grayscale

class ImageProcessingForm:
    def __init__(self, master):
        self.master = master
        master.title("Image Processing Application")

        self.label = Label(master, text="Choose an image to process:")
        self.label.pack()

        self.choose_button = Button(master, text="Choose Image", command=self.choose_image)
        self.choose_button.pack()

        self.process_button = Button(master, text="Process Image", command=self.process_image)
        self.process_button.pack()

        self.image_path = None

    def choose_image(self):
        self.image_path = filedialog.askopenfilename()
        if self.image_path:
            messagebox.showinfo("Image Selected", f"Selected image: {self.image_path}")

    def process_image(self):
        if not self.image_path:
            messagebox.showwarning("No Image", "Please select an image first.")
            return
        
        try:
            image = load_image(self.image_path)
            processed_image = rgb_to_grayscale(image)
            save_image(processed_image, "processed_image.png")
            messagebox.showinfo("Success", "Image processed and saved as 'processed_image.png'")
        except Exception as e:
            messagebox.showerror("Error", str(e))

def run_form():
    root = Tk()
    form = ImageProcessingForm(root)
    root.mainloop()