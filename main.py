import cv2
import mediapipe as mp
import time
import directkeys
PressKey = directkeys.PressKey
ReleaseKey = directkeys.ReleaseKey
right_pressed = directkeys.right_pressed
left_pressed = directkeys.left_pressed

# assign keys (from your directkeys file)
break_key_pressed = left_pressed
accelerator_key_pressed = right_pressed

time.sleep(2.0)
current_key_pressed = set()

mp_draw = mp.solutions.drawing_utils
mp_hands = mp.solutions.hands
tipIds = [4, 8, 12, 16, 20]

video = cv2.VideoCapture(0)

with mp_hands.Hands(
    min_detection_confidence=0.6,
    min_tracking_confidence=0.6,
    max_num_hands=1
) as hands:

    while True:

        ret, image = video.read()
        if not ret:
            continue

        # Convert to RGB for mediapipe
        imgRGB = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        results = hands.process(imgRGB)

        lmList = []
        keyPressed = False
        key_pressed = None

        # ---------------- HAND DETECTION ---------------- #
        if results.multi_hand_landmarks:
            hand_landmark = results.multi_hand_landmarks[0]

            for id, lm in enumerate(hand_landmark.landmark):
                h, w, c = image.shape
                cx, cy = int(lm.x * w), int(lm.y * h)
                lmList.append([id, cx, cy])

            mp_draw.draw_landmarks(image, hand_landmark, mp_hands.HAND_CONNECTIONS)

        # ---------------- FINGER COUNT ---------------- #
        fingers = []
        if lmList:

            # Thumb
            fingers.append(1 if lmList[tipIds[0]][1] > lmList[tipIds[0] - 1][1] else 0)

            # 4 fingers
            for id in range(1, 5):
                fingers.append(1 if lmList[tipIds[id]][2] < lmList[tipIds[id] - 2][2] else 0)

            total = fingers.count(1)

            # ---------------- ACTIONS ---------------- #
            if total == 0:
                cv2.putText(image, "BRAKE", (40, 380),
                            cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 5)

                PressKey(break_key_pressed)
                keyPressed = True
                key_pressed = break_key_pressed
                current_key_pressed = {break_key_pressed}

            elif total == 5:
                cv2.putText(image, "GAS", (40, 380),
                            cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 5)

                PressKey(accelerator_key_pressed)
                keyPressed = True
                key_pressed = accelerator_key_pressed
                current_key_pressed = {accelerator_key_pressed}

        # ----------- RELEASE IF NO GESTURE ------------ #
        if not keyPressed:
            for key in current_key_pressed:
                ReleaseKey(key)
            current_key_pressed.clear()

        cv2.imshow("Frame", image)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

video.release()
cv2.destroyAllWindows()