import cv2

# ---------read image------

img = cv2.imread(r"C:\\Users\\ABC\\OneDrive\\Documents\\computer_vision\\image_project\\sachin.jpg")
# cv2.imshow("my image", img)

#  -----check image-----

if img is None:
    print("Error: Image is not found !")
    exit()
else:
    print("original image",img.shape) 

# ----resize image-----

resized = cv2.resize(img,(500,400))
cv2.imshow("my image", resized)

# convert into Grayscale 

gray = cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
gray_resize = cv2.resize(gray,(600,700))
cv2.imshow("gray image",gray_resize)

# flip image 
 
fliped = cv2.flip(img, 1)
cv2.imshow("flip image", fliped)

# rotate image 

rotated  = cv2.rotate(
    img,
    cv2.ROTATE_180
)
cv2.imshow("rotated image", rotated)

# blur image 

blurred = cv2.GaussianBlur(
    img,
    (111,111),
    0
)
blur_resized = cv2.resize(blurred,(500,400))
cv2.imshow("blurred image", blur_resized )

# save image 

cv2.imwrite("resized.jpg",resized)
cv2.imwrite("gray_resize.jpg",gray_resize)
cv2.imwrite("fliped.jpg",fliped)
cv2.imwrite("rotated.jpg",rotated)
cv2.imwrite("blur_resized.jpg",blur_resized)

print("all images opartions completed !")
print("all images saved succesfully.")


cv2.waitKey()
cv2.destroyAllWindows()