# Import libraries
import cv2
import csv
import os

# Path to your image file
image_path = "img/india.jpg"

# Load the image
image = cv2.imread(image_path)

# Initialize QR Code detector
detector = cv2.QRCodeDetector()

# Detect and decode the QR Code
data, vertices_array, _ = detector.detectAndDecode(image)

if data:
    print("QR Code Data: ", data)

    # Extract image name from the path
    image_name = os.path.basename(image_path)

    # Save results to a CSV file
    with open('qr_code_data.csv', 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([image_name, data])

    print(f" saved to Output Folder: ({image_name}, {data})")
else:
    print("No QR code found.")    

