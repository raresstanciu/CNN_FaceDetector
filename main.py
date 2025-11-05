# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
import cv2
import dlib
import imutils

def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.

def main(filename):
        # read the image from disc
    img = cv2.imread('./FACES/' + filename + '.jpg', 1)

    img1 = img.copy()

    # show the image
    cv2.imshow("Original Image", img1)

    detector = dlib.cnn_face_detection_model_v1('./mmod_human_face_detector.dat')
    faces = detector(img1, 0)
    numberFaces = 0

    for face in faces:
        x1, y1 = face.rect.left(), face.rect.top()
        x2, y2 = face.rect.right(), face.rect.bottom()

        cv2.rectangle(img1, (x1, y1), (x2, y2), (0, 0, 255), 2)
        numberFaces += 1

    cv2.imshow("face detection", img1)
    cv2.imwrite("results.jpg", img1)

    print("number faces detected: ", numberFaces)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')
    main('trudeau01')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
