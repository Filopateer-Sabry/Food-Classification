import cv2
import numpy as np

camera_index = 0
cap = cv2.VideoCapture(camera_index)

if not cap.isOpened():
    print("Error: Unable to access the camera!")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: Unable to capture frame!")
        break

    hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # تحسين حدود لون الموز
    lower_yellow = np.array([22, 120, 120])  # أقل قيمة للموز
    upper_yellow = np.array([30, 255, 255])  # أعلى قيمة للموز
    yellow_mask = cv2.inRange(hsv_frame, lower_yellow, upper_yellow)

    # تحسين حدود لون الفراولة
    lower_red1 = np.array([0, 120, 120])
    upper_red1 = np.array([10, 255, 255])
    lower_red2 = np.array([160, 120, 120])
    upper_red2 = np.array([179, 255, 255])
    red_mask1 = cv2.inRange(hsv_frame, lower_red1, upper_red1)
    red_mask2 = cv2.inRange(hsv_frame, lower_red2, upper_red2)
    red_mask = cv2.bitwise_or(red_mask1, red_mask2)

    masks = [
        (yellow_mask, "Banana", (0, 255, 255)),
        (red_mask, "Strawberry", (0, 0, 255)),
    ]

    for mask, fruit_name, box_color in masks:
        contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        for contour in contours:
            if cv2.contourArea(contour) > 500:
                x, y, w, h = cv2.boundingRect(contour)
                
                
                
                # رسم المستطيل وتسميته على الإطار الكامل
                cv2.rectangle(frame, (x, y), (x + w, y + h), box_color, 2)
                cv2.putText(frame, fruit_name, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, box_color, 2)

    cv2.imshow('Detected Fruits', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
