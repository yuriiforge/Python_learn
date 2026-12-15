import cv2
import time
import glob
import os
from emailing import send_email
from threading import Thread

IMAGES_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images")
os.makedirs(IMAGES_FOLDER, exist_ok=True)

video = cv2.VideoCapture(0)
time.sleep(1)

first_frame = None
status_list = []
event_images = []
email_threads = []
count = 1


def clean_folder():
    print("clean_folder function started")
    images = glob.glob(os.path.join(IMAGES_FOLDER, "*.png"))
    for image in images:
        os.remove(image)
    print("clean_folder function ended")


while True:
    status = 0
    check, frame = video.read()
    if not check:
        print("Could not read from the camera. Is it connected, or used by another app?")
        break

    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray_frame_gau = cv2.GaussianBlur(gray_frame, (21, 21), 0)

    if first_frame is None:
        first_frame = gray_frame_gau

    delta_frame = cv2.absdiff(first_frame, gray_frame_gau)

    thresh_frame = cv2.threshold(delta_frame, 60, 255, cv2.THRESH_BINARY)[1]
    dil_frame = cv2.dilate(thresh_frame, None, iterations=2)
    cv2.imshow("My video", dil_frame)

    contours, _ = cv2.findContours(dil_frame, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    for contour in contours:
        if cv2.contourArea(contour) < 5000:
            continue
        x, y, w, h = cv2.boundingRect(contour)
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 3)
        status = 1

    if status == 1:
        image_path = os.path.join(IMAGES_FOLDER, f"{count}.png")
        cv2.imwrite(image_path, frame)
        event_images.append(image_path)
        count = count + 1

    status_list.append(status)
    status_list = status_list[-2:]

    # The object has just left the view: email the middle picture of this event
    if status_list == [1, 0]:
        image_with_object = event_images[len(event_images) // 2]
        event_images = []
        email_thread = Thread(target=send_email, args=(image_with_object, ))
        email_thread.start()
        email_threads.append(email_thread)

    cv2.imshow("Video", frame)
    key = cv2.waitKey(1)

    if key == ord("q"):
        break

video.release()
cv2.destroyAllWindows()

# Let unfinished emails go out before their pictures are deleted
for email_thread in email_threads:
    email_thread.join()
clean_folder()
