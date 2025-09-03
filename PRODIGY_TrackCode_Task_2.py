from PIL import Image
import os

def process_image(image_path, key):
    """
    Encrypts or decrypts an image using the XOR bitwise operation on each pixel.

    Args:
        image_path (str): The path to the image file.
        key (int): The integer key for the XOR operation.
    """
    try:
        # Open the image file
        img = Image.open(image_path)
        img = img.convert("RGB")  # Ensure image is in RGB format for consistency

        # Get image dimensions and pixel data
        width, height = img.size
        pixels = img.load()

        # Create a new blank image to store the result
        new_img = Image.new("RGB", (width, height))
        new_pixels = new_img.load()

        # Iterate through each pixel and apply the XOR operation
        for x in range(width):
            for y in range(height):
                r, g, b = pixels[x, y]
                
                # Apply XOR operation to each color channel
                new_pixels[x, y] = (r ^ key, g ^ key, b ^ key)

        # Get the original file name and extension
        file_name, file_ext = os.path.splitext(image_path)
        
        # Save the processed image with a new name
        output_path = f"{file_name}_processed{file_ext}"
        new_img.save(output_path)
        
        print(f"Image processed successfully! Saved as '{output_path}'")
    
    except FileNotFoundError:
        print(f"Error: The file at '{image_path}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

def main():
    """
    Main function to handle user interaction.
    """
    print("Welcome to the Image Encryption/Decryption Tool!")
    
    # Get user inputs
    input_path = input("Enter the path to the image file: ")
    try:
        key = int(input("Enter an integer key (0-255): "))
        if not 0 <= key <= 255:
            print("Warning: Key should be between 0 and 255 for standard RGB values. Using this key may not produce the desired result.")
    except ValueError:
        print("Invalid key. Please enter an integer.")
        return

    # Process the image with the provided key
    process_image(input_path, key)
    
if __name__ == "__main__":
    main()