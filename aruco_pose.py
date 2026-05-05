import cv2
import numpy as np

# Load camera calibration
camera_matrix = np.load('camera_matrix.npy')
dist_coeffs = np.load('dist_coeffs.npy')

# Marker size in meters (measure your printed/displayed marker)
# For phone screen roughly 5cm = 0.05 meters
MARKER_SIZE = 0.05

# Load dictionary and detector
aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_6X6_250)
parameters = cv2.aruco.DetectorParameters()
parameters.adaptiveThreshWinSizeMin = 3
parameters.adaptiveThreshWinSizeMax = 53
parameters.adaptiveThreshWinSizeStep = 4
parameters.minMarkerPerimeterRate = 0.01
detector = cv2.aruco.ArucoDetector(aruco_dict, parameters)

# Open webcam
cap = cv2.VideoCapture(0)
print("✅ Pose estimation running!")
print("Point camera at marker — Press Q to quit")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    corners, ids, rejected = detector.detectMarkers(gray)

    if ids is not None:
        cv2.aruco.drawDetectedMarkers(frame, corners, ids)

        for i in range(len(ids)):
            # Estimate pose for each marker
            obj_points = np.array([
                [-MARKER_SIZE/2,  MARKER_SIZE/2, 0],
                [ MARKER_SIZE/2,  MARKER_SIZE/2, 0],
                [ MARKER_SIZE/2, -MARKER_SIZE/2, 0],
                [-MARKER_SIZE/2, -MARKER_SIZE/2, 0]
            ], dtype=np.float32)

            img_points = corners[i][0].astype(np.float32)

            success, rvec, tvec = cv2.solvePnP(
                obj_points, img_points,
                camera_matrix, dist_coeffs
            )

            if success:
                # Draw 3D axes on marker
                cv2.drawFrameAxes(frame, camera_matrix, dist_coeffs,
                                  rvec, tvec, MARKER_SIZE * 0.8)

                # Show position on screen
                x = tvec[0][0]
                y = tvec[1][0]
                z = tvec[2][0]

                cv2.putText(frame,
                    f"ID:{ids[i][0]} X:{x:.2f} Y:{y:.2f} Z:{z:.2f}m",
                    (10, 30 + i * 30),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6, (0, 255, 0), 2)

                print(f"Marker {ids[i][0]} → X:{x:.3f} Y:{y:.3f} Z:{z:.3f} meters")

    else:
        cv2.putText(frame, "No marker detected",
                    (10, 30), cv2.FONT_HERSHEY_SIMPLEX,
                    0.7, (0, 0, 255), 2)

    cv2.imshow('ArUco Pose Estimation', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()