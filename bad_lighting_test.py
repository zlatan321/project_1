import cv2
import time

# Load dictionary and detector
aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_6X6_250)
parameters = cv2.aruco.DetectorParameters()
parameters.adaptiveThreshWinSizeMin = 3
parameters.adaptiveThreshWinSizeMax = 53
parameters.adaptiveThreshWinSizeStep = 4
parameters.minMarkerPerimeterRate = 0.01
detector = cv2.aruco.ArucoDetector(aruco_dict, parameters)

cap = cv2.VideoCapture(0)

# Stats
total_frames = 0
detected_frames = 0
condition = "Normal lighting"

print("🔬 Bad Lighting Test")
print("We will test 3 conditions for 10 seconds each")
print("Press SPACE to start each condition, Q to quit\n")
print("Condition 1: Normal lighting")
print("Condition 2: Dim lighting (turn off lights)")
print("Condition 3: Very dark (cover most light sources)")

conditions = [
    "Normal Lighting",
    "Dim Lighting",
    "Very Dark"
]
results = {}

for condition in conditions:
    total_frames = 0
    detected_frames = 0

    print(f"\n⏳ Get ready for: {condition}")
    print("Press SPACE when ready...")

    # Wait for space
    while True:
        ret, frame = cap.read()
        cv2.putText(frame, f"Get ready: {condition}",
                    (10, 30), cv2.FONT_HERSHEY_SIMPLEX,
                    0.8, (255, 255, 0), 2)
        cv2.putText(frame, "Press SPACE when ready",
                    (10, 70), cv2.FONT_HERSHEY_SIMPLEX,
                    0.7, (255, 255, 0), 2)
        cv2.imshow('Bad Lighting Test', frame)
        if cv2.waitKey(1) & 0xFF == ord(' '):
            break

    # Test for 10 seconds
    print(f"🔴 Recording {condition} for 10 seconds...")
    start_time = time.time()

    while time.time() - start_time < 10:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        corners, ids, rejected = detector.detectMarkers(gray)

        total_frames += 1

        if ids is not None:
            detected_frames += 1
            cv2.aruco.drawDetectedMarkers(frame, corners, ids)
            status_color = (0, 255, 0)
            status = "DETECTED ✅"
        else:
            status_color = (0, 0, 255)
            status = "NOT DETECTED ❌"

        # Show info
        elapsed = time.time() - start_time
        remaining = 10 - elapsed
        detection_rate = (detected_frames / total_frames * 100) if total_frames > 0 else 0

        cv2.putText(frame, f"Condition: {condition}",
                    (10, 30), cv2.FONT_HERSHEY_SIMPLEX,
                    0.7, (255, 255, 0), 2)
        cv2.putText(frame, f"Status: {status}",
                    (10, 65), cv2.FONT_HERSHEY_SIMPLEX,
                    0.7, status_color, 2)
        cv2.putText(frame, f"Detection Rate: {detection_rate:.1f}%",
                    (10, 100), cv2.FONT_HERSHEY_SIMPLEX,
                    0.7, (255, 255, 0), 2)
        cv2.putText(frame, f"Time remaining: {remaining:.1f}s",
                    (10, 135), cv2.FONT_HERSHEY_SIMPLEX,
                    0.7, (255, 255, 0), 2)

        cv2.imshow('Bad Lighting Test', frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Save results
    rate = (detected_frames / total_frames * 100) if total_frames > 0 else 0
    results[condition] = {
        'total': total_frames,
        'detected': detected_frames,
        'rate': rate
    }
    print(f"✅ {condition}: {rate:.1f}% detection rate ({detected_frames}/{total_frames} frames)")

cap.release()
cv2.destroyAllWindows()

# Print final summary
print("\n" + "="*50)
print("📊 FINAL RESULTS SUMMARY")
print("="*50)
for condition, data in results.items():
    bar = "█" * int(data['rate'] / 5) + "░" * (20 - int(data['rate'] / 5))
    print(f"{condition:20} | {bar} | {data['rate']:.1f}%")
print("="*50)
print("\nThis shows why DeepArUco++ is needed!")
print("Classical ArUco fails in bad lighting conditions.")
