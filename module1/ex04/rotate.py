from load_image import ft_load
import matplotlib.pyplot as plt
import numpy as np


def main():
    """
    Load, crop, and display the animal image.
    """
    try:
        img = ft_load("animal.jpeg")
        if img is None:
            return

        crop = img[100:500, 450:850, 0]
        print(f"The shape of image is: {crop.shape}")
        print(crop)

        transposed = np.array(transpose_image(crop))
        print(f"New shape after Transpose: {transposed.shape}")
        print(transposed)

        plt.imshow(transposed, cmap="gray")
        plt.show()

    except Exception as e:
        print(f"Error: {e}")


def transpose_image(image):
    """Transpose a 2D array using two loops."""
    height, width = image.shape
    transposed = []

    for col in range(width):
        new_row = []
        for row in range(height):
            new_row.append(image[row, col])
        transposed.append(new_row)

    return transposed


if __name__ == "__main__":
    main()
