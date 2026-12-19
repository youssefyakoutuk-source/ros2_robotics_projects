
import cv2

image_path = "opencv_images/cat.jpg"

image = cv2.imread(image_path)

if image is None:
    print("Image not found!")
else:
    print("Image loaded successfully!")
    cv2.imshow("My First OpenCV Image", image)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
