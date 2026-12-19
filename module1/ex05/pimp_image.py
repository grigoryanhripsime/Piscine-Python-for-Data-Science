import matplotlib.pyplot as plt
from numpy import ndarray as array


def ft_invert(array) -> array:
    """
    Inverts the color of the image received.
    """
    result = 255 - array
    plt.imshow(result)
    plt.show()
    return result


def ft_red(array) -> array:
    """
    Keep only the red channel of an RGB image.
    """
    result = array * [1, 0, 0]
    plt.imshow(result)
    plt.show()
    return result


def ft_green(array) -> array:
    """
    Keep only the green channel of an RGB image.
    """
    result = array.copy()
    result[:, :, 0] = array[:, :, 0] - array[:, :, 0]
    result[:, :, 2] = array[:, :, 2] - array[:, :, 2]
    plt.imshow(result)
    plt.show()
    return result


def ft_blue(array) -> array:
    """
    Keep only the blue channel of an RGB image.
    """
    result = array.copy()
    result[:, :, 0] = 0
    result[:, :, 1] = 0
    plt.imshow(result)
    plt.show()
    return result


def ft_grey(array) -> array:
    """Convert an RGB image to grey while keeping three channels."""
    intensity = array.sum(axis=2) / 3
    result = array.copy()
    result[:, :, 0] = intensity
    result[:, :, 1] = intensity
    result[:, :, 2] = intensity
    plt.imshow(result)
    plt.show()
    return result
