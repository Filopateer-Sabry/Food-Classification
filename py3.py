import cv2
import numpy as np
import tkinter as tk

# الحصول على حجم شاشة اللابتوب
root = tk.Tk()
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

# إعداد الكاميرا
camera_index = 0
cap = cv2.VideoCapture(camera_index)

# ضبط حجم الفيديو ليطابق حجم الشاشة
cap.set(cv2.CAP_PROP_FRAME_WIDTH, screen_width)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, screen_height)

if not cap.isOpened():
    print("Error: Unable to access the camera!")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: Unable to capture frame!")
        break

    # تحويل الإطار إلى HSV
    hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # إعداد الأقنعة لكل فاكهة
    lower_yellow = np.array([22, 120, 120])
    upper_yellow = np.array([30, 255, 255])
    yellow_mask = cv2.inRange(hsv_frame, lower_yellow, upper_yellow)

    lower_red1 = np.array([0, 120, 120])
    upper_red1 = np.array([10, 255, 255])
    lower_red2 = np.array([160, 120, 120])
    upper_red2 = np.array([179, 255, 255])
    red_mask1 = cv2.inRange(hsv_frame, lower_red1, upper_red1)
    red_mask2 = cv2.inRange(hsv_frame, lower_red2, upper_red2)
    red_mask = cv2.bitwise_or(red_mask1, red_mask2)

    lower_orange = np.array([10, 120, 120])
    upper_orange = np.array([20, 255, 255])
    orange_mask = cv2.inRange(hsv_frame, lower_orange, upper_orange)

    # تحسين الأقنعة
    kernel = np.ones((3, 3), np.uint8)
    yellow_mask = cv2.erode(yellow_mask, kernel, iterations=1)
    yellow_mask = cv2.dilate(yellow_mask, kernel, iterations=1)

    red_mask = cv2.erode(red_mask, kernel, iterations=1)
    red_mask = cv2.dilate(red_mask, kernel, iterations=1)

    orange_mask = cv2.erode(orange_mask, kernel, iterations=1)
    orange_mask = cv2.dilate(orange_mask, kernel, iterations=1)

    # قائمة الفواكه
    masks = [
        (yellow_mask, "Banana", (0, 255, 255)),
        (red_mask, "Strawberry", (0, 0, 255)),
        (orange_mask, "Orange", (0, 165, 255)),
    ]

    # الكشف عن الحدود ورسم المستطيلات
    for mask, fruit_name, box_color in masks:
        contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
        for contour in contours:
            if cv2.contourArea(contour) > 500:  # تجاهل الكائنات الصغيرة
                x, y, w, h = cv2.boundingRect(contour)
                cv2.rectangle(frame, (x, y), (x + w, y + h), box_color, 2)
                cv2.putText(frame, fruit_name, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, box_color, 2)

    # عرض الفيديو
    frame_resized = cv2.resize(frame, (screen_width, screen_height))  # ضبط الإطار بحجم الشاشة
    cv2.imshow('Detected Fruits', frame_resized)

    # إنهاء البرنامج عند الضغط على 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# تحرير الموارد
cap.release()
cv2.destroyAllWindows()
