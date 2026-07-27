import os
from datetime import datetime
import cv2


# Function to save detected face images
def save_detected_face(img, name, faceloc, save_path="DetectedFaces"):
    # Create the directory if it doesn't exist
    if not os.path.exists(save_path):
        os.makedirs(save_path)
    
    # Extract face location
    y1, x2, y2, x1 = faceloc
    y1, x2, y2, x1 = y1 * 4, x2 * 4, y2 * 4, x1 * 4  # Rescale to original size
    
    # Crop the face
    face_img = img[y1:y2, x1:x2]
    
    # Create a unique file name
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    file_name = f"{save_path}/{name}_{timestamp}.jpg"
    
    # Save the image
    cv2.imwrite(file_name, face_img)
    print(f"Saved: {file_name}")
    
    
# Function to save unknown faces
def save_unknown_face(img, faceloc, save_path="UnknownFaces"):
    if not os.path.exists(save_path):
        os.makedirs(save_path)

    y1, x2, y2, x1 = faceloc
    y1, x2, y2, x1 = y1 * 4, x2 * 4, y2 * 4, x1 * 4  # Rescale to original size
    face_img = img[y1:y2, x1:x2]
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    file_name = f"{save_path}/Unknown_{timestamp}.jpg"
    cv2.imwrite(file_name, face_img)
    print(f"Saved unknown face: {file_name}")