import cv2


def main():
    """Load an image and apply basic processing operations."""
    image = cv2.imread("image.jpg")

    if image is None:
        raise FileNotFoundError(
            "image.jpg was not found. Add an image to the repository or change the path."
        )

    grayscale = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    resized = cv2.resize(grayscale, (500, 500))
    blurred = cv2.GaussianBlur(resized, (5, 5), 0)
    edges = cv2.Canny(blurred, 100, 200)

    cv2.imwrite("grayscale.jpg", resized)
    cv2.imwrite("blurred.jpg", blurred)
    cv2.imwrite("edges.jpg", edges)

    print("Processing complete: grayscale.jpg, blurred.jpg, edges.jpg")


if __name__ == "__main__":
    main()
