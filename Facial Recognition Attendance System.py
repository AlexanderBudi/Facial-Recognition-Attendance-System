import face_recognition
import cv2
import numpy as np
import csv
import os
import glob
from datetime import datetime

video_capture = cv2.VideoCapture(0)

Donald_image = face_recognition.load_image_file("Photos/Donald Trump.jpg")
Donald_encoding = face_recognition.face_encodings(Donald_image)[0]

Kim_image = face_recognition.load_image_file("Photos/Kim.jpg")
Kim_encoding = face_recognition.face_encodings(Kim_image)[0]

Jungkook_image = face_recognition.load_image_file("Photos/Jungkook.jpg")
Jungkook_encoding = face_recognition.face_encodings(Jungkook_image)[0]

known_face_encoding = [
    Donald_encoding,Kim_encoding,Jungkook_encoding
]

known_face_names = [
    "Donald", "Kim", "Jungkook"
]

employees = known_face_names.copy()

face_locations = []
face_encodings = []
face_names = []
s = True

startup_time = datetime.now()
current_date = startup_time.strftime("%Y-%m-%d")

f = open(current_date+'.csv','w+',newline = '')
lnwriter = csv.writer(f)

while True:
    ret,frame = video_capture.read()
    if not ret:
        print("Warning: failed to grab frame. Retrying...")
        continue
    right_now = datetime.now()
    small_frame = cv2.resize(frame,(0,0),fx=0.25,fy=0.25)
    rgb_small_frame = np.ascontiguousarray(small_frame[:, :, ::-1])
    if s:
        face_locations = face_recognition.face_locations(rgb_small_frame)
        face_encodings = face_recognition.face_encodings(rgb_small_frame,face_locations)
        face_names = []
        for face_encoding in face_encodings:
            match = face_recognition.compare_faces(known_face_encoding,face_encoding)
            name = ""
            face_distance = face_recognition.face_distance(known_face_encoding,face_encoding)
            best_match_index = np.argmin(face_distance)
            if match[best_match_index]:
                name = known_face_names[best_match_index]
            
            face_names.append(name)
            if name in known_face_names:
                if name in employees:
                    employees.remove(name)
                    print(employees)
                    time = right_now.strftime("%H-%M-%S")
                    lnwriter.writerow([name,time])

    cv2.imshow("attendance system",frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

video_capture.release()
cv2.destroyAllWindows()
f.close()