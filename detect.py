from ultralytics import YOLO
import cv2

model = YOLO("yolov8n.pt")
camera = cv2.VideoCapture(0)
window = "Object Detection - press q or Esc to quit"

# resizable window that keeps the whole picture visible
cv2.namedWindow(window, cv2.WINDOW_NORMAL | cv2.WINDOW_KEEPRATIO)
cv2.resizeWindow(window, 800, 600)

while True:
    ok, frame = camera.read()
    if not ok:
        print("Camera not found")
        break

    results = model(frame, conf=0.5, verbose=False)
    cv2.imshow(window, results[0].plot())

    key = cv2.waitKey(1) & 0xFF
    if key in (ord("q"), 27):   # 27 = Esc
        break
    if cv2.getWindowProperty(window, cv2.WND_PROP_VISIBLE) < 1:   # X button
        break

camera.release()
cv2.destroyAllWindows()