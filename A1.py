import cv2
import numpy as np

def apply_color_filter(image, filter_type, intensity=0):
    filtered_image = image.copy()

    if filter_type == "red_tint":
        filtered_image[:, :, 1] = 0
        filtered_image[:, :, 0] = 0

    elif filter_type == "blue_tint":
        filtered_image[:, :, 1] = 0
        filtered_image[:, :, 2] = 0

    elif filter_type == "green_tint":
        filtered_image[:, :, 0] = 0
        filtered_image[:, :, 2] = 0

    elif filter_type == "increase_red":
        filtered_image[:, :, 2] = cv2.add(filtered_image[:, :, 2], intensity)

    elif filter_type == "decrease_blue":
        filtered_image[:, :, 0] = cv2.subtract(filtered_image[:, :, 0], intensity)

    return filtered_image


image_path = 'couleur-dog-10216354_1920.jpg'
image = cv2.imread(image_path)

if image is None:
    print("Error: Image not found!")
else:
    print("Available filters:")
    print("1 - Red Tint")
    print("2 - Blue Tint")
    print("3 - Green Tint")
    print("4 - Increase Red Intensity")
    print("5 - Decrease Blue Intensity")

    choice = input("Enter filter number: ")

    intensity = 0
    filter_type = "original"

    if choice == '1':
        filter_type = "red_tint"
    elif choice == '2':
        filter_type = "blue_tint"
    elif choice == '3':
        filter_type = "green_tint"
    elif choice == '4':
        filter_type = "increase_red"
        intensity = int(input("Enter intensity (0–255): "))
    elif choice == '5':
        filter_type = "decrease_blue"
        intensity = int(input("Enter intensity (0–255): "))
    else:
        print("Invalid choice!")

    filtered_image = apply_color_filter(image, filter_type, intensity)

    cv2.imshow("Filtered Image", filtered_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()