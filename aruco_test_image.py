import cv2

# Load the marker image we generated
image = cv2.imread('aruco_marker_0.png')

# Load dictionary and detector
aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_6X6_250)
parameters = cv2.aruco.DetectorParameters()
detector = cv2.aruco.ArucoDetector(aruco_dict, parameters)

# Detect markers
corners, ids, rejected = detector.detectMarkers(image)

if ids is not None:
    print(f"✅ Marker detected! ID: {ids.flatten()}")
    cv2.aruco.drawDetectedMarkers(image, corners, ids)
else:
    print("❌ No marker detected")

cv2.imshow('Result', image)
cv2.waitKey(0)
cv2.destroyAllWindows()