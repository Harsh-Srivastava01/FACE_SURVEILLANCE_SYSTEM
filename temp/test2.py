import cv2
import numpy as np
import os

# Create a folder to save individual photos if it doesn't exist
save_folder = "saved_people_photos"
if not os.path.exists(save_folder):
    os.makedirs(save_folder)

# Load YOLO
net = cv2.dnn.readNet("yolov3.weights", "yolov3.cfg")
layer_names = net.getLayerNames()

# Get output layer indices
output_layers = [layer_names[i - 1] for i in net.getUnconnectedOutLayers()]

# Initialize webcam capture
cap = cv2.VideoCapture(0)  # 0 for the default webcam

# Variables for person tracking
person_id_counter = 0
tracked_people = {}  # Dictionary to store unique ids for tracked people (based on their center coordinates)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    
    height, width, channels = frame.shape
    
    # Prepare frame for YOLO
    blob = cv2.dnn.blobFromImage(frame, 0.00392, (416, 416), (0, 0, 0), True, crop=False)
    net.setInput(blob)
    outs = net.forward(output_layers)
    
    # Process detections
    class_ids = []
    confidences = []
    boxes = []
    centers = []  # To store the centers of the bounding boxes for tracking people
    for out in outs:
        for detection in out:
            scores = detection[5:]
            class_id = np.argmax(scores)
            confidence = scores[class_id]
            if confidence > 0.5 and class_id == 0:  # We only care about people (class_id = 0)
                center_x = int(detection[0] * width)
                center_y = int(detection[1] * height)
                w = int(detection[2] * width)
                h = int(detection[3] * height)
                x = int(center_x - w / 2)
                y = int(center_y - h / 2)
                boxes.append([x, y, w, h])
                confidences.append(float(confidence))
                class_ids.append(class_id)
                centers.append((center_x, center_y))
    
    # Apply Non-maxima Suppression
    indexes = cv2.dnn.NMSBoxes(boxes, confidences, 0.5, 0.4)
    
    count = 0
    for i in range(len(centers)):
        center_x, center_y = centers[i]
        new_person = True
        
        # Track and check if this person is already tracked
        for person_id, (prev_center_x, prev_center_y) in tracked_people.items():
            # Calculate Euclidean distance between previous center and current center
            distance = np.sqrt((center_x - prev_center_x) ** 2 + (center_y - prev_center_y) ** 2)
            
            # If the distance is small, it's the same person (threshold = 50 pixels)
            if distance < 50:
                new_person = False
                break
        
        # If new person, count them and save the image
        if new_person:
            count += 1
            person_id_counter += 1
            tracked_people[person_id_counter] = (center_x, center_y)
            x, y, w, h = boxes[i]
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            
            # Save the person's photo (crop the bounding box area)
            person_photo = frame[y:y + h, x:x + w]
            person_filename = os.path.join(save_folder, f"person_{person_id_counter}.jpg")
            cv2.imwrite(person_filename, person_photo)

    # Display the result
    cv2.putText(frame, f"People count: {count}", (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
    cv2.imshow("Crowd Count", frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):  # Press 'q' to quit
        break

cap.release()
cv2.destroyAllWindows()
