import cv2
import face_recognition
import os
import numpy as np
import geocoder
from datetime import datetime
#from BackendCode import Attendance
#from BackendCode import CrowdCount
#from BackendCode import SpotedAlert
from BackendCode import notification_alert

#import pickle

path = 'C:\\Users\harsh\.spyder-py3\Final Year Project B\Final Year Project\dada_set'


images = []
classNames = []
mylist  = os.listdir(path)

for cl in mylist:
    curImg = cv2.imread(f'{path}/{cl}')
    images.append(curImg)
    classNames.append(os.path.splitext(cl)[0])
    

def findEncodings(images):
    encodeList = []
    for img in images:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        encoded_face = face_recognition.face_encodings(img)[0]
        encodeList.append(encoded_face)
    return encodeList
encoded_face_train = findEncodings(images)
            
         
            
         
            
         
            
         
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

    
    
    
    
    
# take pictures from webcam 
def Camera(arg):
    cap  = cv2.VideoCapture(0)
    #cap  = cv2.VideoCapture(0, cv2.CAP_FFMPEG)
    while True:
        success, img = cap.read()
        imgS = cv2.resize(img, (0,0), None, 0.25,0.25)
        imgS = cv2.cvtColor(imgS, cv2.COLOR_BGR2RGB)
        faces_in_frame = face_recognition.face_locations(imgS)
        encoded_faces = face_recognition.face_encodings(imgS, faces_in_frame)
        for encode_face, faceloc in zip(encoded_faces,faces_in_frame):
            matches = face_recognition.compare_faces(encoded_face_train, encode_face)
            faceDist = face_recognition.face_distance(encoded_face_train, encode_face)
            matchIndex = np.argmin(faceDist)
            print(matchIndex)
            if matches[matchIndex]:
                name = classNames[matchIndex].upper().lower()
                y1,x2,y2,x1 = faceloc
                # since we scaled down by 4 times
                y1, x2,y2,x1 = y1*4,x2*4,y2*4,x1*4
                cv2.rectangle(img,(x1,y1),(x2,y2),(0,255,0),2)
                cv2.rectangle(img, (x1,y2-35),(x2,y2), (0,255,0), cv2.FILLED)
                cv2.putText(img,name, (x1+6,y2-5), cv2.FONT_HERSHEY_COMPLEX,1,(255,255,255),2)

 
                   
                if arg=='CC':
                    
                    
                    g = geocoder.ip('me')

                    if g.ok:
                        latitude = g.latlng[0]
                        longitude = g.latlng[1]
                        print(f"Latitude: {latitude}, Longitude: {longitude}")
                        address = g.address
                        print(f"Address: {address}")
                    else:
                        print("Unable to get location.")
                    time = datetime.now().strftime('%Y%m%d_%H%M%S')
                    notification_alert.notification(latitude,longitude,address, name, time)
                    
                    
                    
                    #save_unknown_face(img, faceloc)
                    save_detected_face(img, name, faceloc)
                    
                    #begining phase
            else:
                save_unknown_face(img, faceloc)
                
        cv2.imshow('webcam', img)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
#Camera('CC')


    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    