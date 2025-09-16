def load_image(file_path):
    from PIL import Image
    return Image.open(file_path)

def save_image(image, file_path):
    image.save(file_path)

def resize_image(image, size):
    return image.resize(size)

def convert_to_grayscale(image):
    return image.convert("L")