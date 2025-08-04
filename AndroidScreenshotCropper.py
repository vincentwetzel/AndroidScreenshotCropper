import os

from PIL import Image
def main():

    # Open the image file
    img_dir = os.getcwd()

    for fname in os.listdir(img_dir):
        ext = os.path.splitext(fname)[1]
        if (ext == ".jpg" or ext == ".png") and fname[0] != "_":
            img = Image.open(fname)

            # Define the cropping box (left, upper, right, lower)
            # These coordinates define the top-left (left, upper) and bottom-right (right, lower) corners of the cropped area.
            # My screen size is 1080 x 2400. Most of the cropped images are 1080 x 1920
            left = 0
            upper = 115
            right = 1080
            lower = 1920 + upper

            # Crop the image
            cropped_img = img.crop((left, upper, right, lower))

            # Save or display the cropped image
            cropped_img.save("_" + fname)
            cropped_img.show()

if __name__ == '__main__':
    main()