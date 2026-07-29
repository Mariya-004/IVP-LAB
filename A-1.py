import cv2
import matplotlib.pyplot as plt

# Read the grayscale image
img = cv2.imread('grayscale.jfif', cv2.IMREAD_GRAYSCALE)

# Apply negative transformation
negative = 255 - img

# Display the images
plt.figure(figsize=(10,5))

plt.subplot(1,2,1)
plt.imshow(img, cmap='gray')
plt.title("Original Image")
plt.axis('off')

plt.subplot(1,2,2)
plt.imshow(negative, cmap='gray')
plt.title("Negative Image")
plt.axis('off')

plt.show()

# Save the result
cv2.imwrite('negative_image.jpg', negative)
