import cv2
import os

os.makedirs('calibration_images', exist_ok=True)

cap = cv2.VideoCapture(0)
count = 0
print("📸 Press SPACE to capture — need at least 15 photos")
print("Move the chessboard to different angles each time!")
print("Press Q to finish")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Show instructions on screen
    cv2.putText(frame, f"Captured: {count}/15 — SPACE to capture, Q to quit",
                (10, 30), cv2.FONT_HERSHEY_SIMPLEX,
                0.6, (0, 255, 0), 2)

    cv2.imshow('Calibration — Move chessboard around', frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord(' '):
        filename = f'calibration_images/frame_{count:02d}.png'
        cv2.imwrite(filename, frame)
        count += 1
        print(f"✅ Saved {filename}")
    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
print(f"Done! Captured {count} images")