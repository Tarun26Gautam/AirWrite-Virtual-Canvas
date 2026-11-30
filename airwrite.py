import cv2
import mediapipe as mp
from collections import deque
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.6,
    min_tracking_confidence=0.6
)
mp_draw = mp.solutions.drawing_utils
cap = cv2.VideoCapture(0)
bpoints = deque(maxlen=1024)
gpoints = deque(maxlen=1024)
rpoints = deque(maxlen=1024)
ypoints = deque(maxlen=1024)
paintWindow = None
colorIndex = 0  
print("Air Canvas Active - Hawa mein ungli se likhein!")
while cap.isOpened():
    success, frame = cap.read()    
    if not success:
        break
    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    cv2.rectangle(frame, (40, 10), (140, 65), (255, 0, 0), -1)     # Blue
    cv2.rectangle(frame, (160, 10), (260, 65), (0, 255, 0), -1)    # Green
    cv2.rectangle(frame, (280, 10), (380, 65), (0, 0, 255), -1)    # Red
    cv2.rectangle(frame, (400, 10), (500, 65), (0, 255, 255), -1)  # Yellow
    cv2.rectangle(frame, (520, 10), (620, 65), (50, 50, 50), -1)   # CLEAR ALL
    cv2.putText(frame, "BLUE", (65, 42), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    cv2.putText(frame, "GREEN", (180, 42), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    cv2.putText(frame, "RED", (310, 42), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    cv2.putText(frame, "YELLOW", (415, 42), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)
    cv2.putText(frame, "CLEAR", (540, 42), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    results = hands.process(rgb_frame)
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            ix = int(hand_landmarks.landmark[8].x * w)
            iy = int(hand_landmarks.landmark[8].y * h)
            tx = int(hand_landmarks.landmark[4].x * w)
            ty = int(hand_landmarks.landmark[4].y * h)
            cv2.circle(frame, (ix, iy), 8, (0, 255, 255), -1)
            if iy <= 65:
                if 40 <= ix <= 140:
                    colorIndex = 0 # Blue
                elif 160 <= ix <= 260:
                    colorIndex = 1 # Green
                elif 280 <= ix <= 380:
                    colorIndex = 2 # Red
                elif 400 <= ix <= 500:
                    colorIndex = 3 # Yellow
                elif 520 <= ix <= 620:
                    bpoints.clear()
                    gpoints.clear()
                    rpoints.clear()
                    ypoints.clear()
            else:
                if colorIndex == 0:
                    bpoints.appendleft((ix, iy))
                elif colorIndex == 1:
                    gpoints.appendleft((ix, iy))
                elif colorIndex == 2:
                    rpoints.appendleft((ix, iy))
                elif colorIndex == 3:
                    ypoints.appendleft((ix, iy))
    points = [bpoints, gpoints, rpoints, ypoints]
    colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (0, 255, 255)]
    for i in range(len(points)):
        for j in range(1, len(points[i])):
            if points[i][j - 1] is None or points[i][j] is None:
                continue
            cv2.line(frame, points[i][j - 1], points[i][j], colors[i], 4)
    cv2.putText(frame, "Made by TARUN GAUTAM....Use your Index Finger to Draw in Air. Touch top buttons to change color.", (15, h - 15),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
    cv2.imshow("BCA Project - Air Canvas", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()