import tkinter as tk
from form import ImageProcessingForm

def main():
    root = tk.Tk()
    app = ImageProcessingForm(root)
    app.run()

if __name__ == "__main__":
    main()