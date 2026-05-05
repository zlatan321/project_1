import cv2
import numpy as np

# Choose the ArUco dictionary
aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_6X6_250)

# Generate marker
marker_image = cv2.aruco.generateImageMarker(aruco_dict, 0, 200)

# Add white border around it
border_size = 40
marker_with_border = cv2.copyMakeBorder(
    marker_image,
    border_size, border_size, border_size, border_size,
    cv2.BORDER_CONSTANT,
    value=255  # white
)

# Save it
cv2.imwrite('aruco_marker_0.png', marker_with_border)
print("✅ Marker saved with white border!")

# Show it
cv2.imshow('Marker', marker_with_border)
cv2.waitKey(0)
cv2.destroyAllWindows()