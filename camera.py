"""
==========================================================
AgriVision AI
Camera Module
Version 2.0
Raspberry Pi Touchscreen Ready
==========================================================
"""

import os
import cv2
from datetime import datetime

# ==========================================================
# CAMERA CLASS
# ==========================================================

class CameraManager:

    def __init__(self):

        self.cap = None

        self.camera_index = 0

        self.running = False

        self.width = 1280

        self.height = 720

        self.fps = 30

        self.current_frame = None

        self.last_capture = None

    # ======================================================
    # OPEN CAMERA
    # ======================================================

    def open_camera(self):

        if self.running:
            return True

        # Windows (DirectShow)

        self.cap = cv2.VideoCapture(
            self.camera_index,
            cv2.CAP_DSHOW
        )

        # Raspberry Pi / Linux fallback

        if not self.cap.isOpened():

            self.cap.release()

            self.cap = cv2.VideoCapture(
                self.camera_index
            )

        if not self.cap.isOpened():

            self.cap = None

            return False

        self.cap.set(
            cv2.CAP_PROP_FRAME_WIDTH,
            self.width
        )

        self.cap.set(
            cv2.CAP_PROP_FRAME_HEIGHT,
            self.height
        )

        self.cap.set(
            cv2.CAP_PROP_FPS,
            self.fps
        )

        self.running = True

        return True

    # ======================================================
    # READ FRAME
    # ======================================================

    def read_frame(self):

        if not self.running:

            return None

        if self.cap is None:

            return None

        ret, frame = self.cap.read()

        if not ret:

            return None

        self.current_frame = frame.copy()

        return frame

    # ======================================================
    # GET CURRENT FRAME
    # ======================================================

    def get_current_frame(self):

        return self.current_frame

    # ======================================================
    # CAMERA STATUS
    # ======================================================

    def is_open(self):

        return self.running

    # ======================================================
    # CHANGE CAMERA
    # ======================================================

    def set_camera_index(self, index):

        self.camera_index = index

    # ======================================================
    # CHANGE RESOLUTION
    # ======================================================

    def set_resolution(self, width, height):

        self.width = width

        self.height = height

        if self.cap is not None:

            self.cap.set(
                cv2.CAP_PROP_FRAME_WIDTH,
                width
            )

            self.cap.set(
                cv2.CAP_PROP_FRAME_HEIGHT,
                height
            )

    # ======================================================
    # CLOSE CAMERA
    # ======================================================

    def close_camera(self):

        self.running = False

        if self.cap is not None:

            self.cap.release()

            self.cap = None

    # ======================================================
    # CREATE SAVE FOLDER
    # ======================================================

    def create_capture_folder(self):

        today = datetime.now().strftime("%Y-%m-%d")

        folder = os.path.join(
            "captured_images",
            today
        )

        os.makedirs(
            folder,
            exist_ok=True
        )

        return folder

    # ======================================================
    # SANITIZE FILENAME
    # ======================================================

    def sanitize_text(self, text):

        text = str(text)

        text = text.replace(" ", "_")

        text = text.replace("/", "_")

        text = text.replace("\\", "_")

        text = text.replace(":", "_")

        text = text.replace("*", "")

        text = text.replace("?", "")

        text = text.replace("\"", "")

        text = text.replace("<", "")

        text = text.replace(">", "")

        text = text.replace("|", "")

        return text

    # ======================================================
    # GENERATE IMAGE NAME
    # ======================================================

    def generate_filename(
        self,
        disease,
        ai_level
    ):

        disease = self.sanitize_text(
            disease
        )

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        filename = (
            f"{disease}"
            f"_AI{ai_level}"
            f"_{timestamp}.jpg"
        )

        return filename

    # ======================================================
    # SAVE FRAME
    # ======================================================

    def save_frame(

        self,

        frame,

        disease="Unknown",

        ai_level=0

    ):

        if frame is None:

            return None

        folder = self.create_capture_folder()

        filename = self.generate_filename(

            disease,

            ai_level

        )

        path = os.path.join(

            folder,

            filename

        )

        success = cv2.imwrite(path, frame)

        if not success:
            return None

        self.last_capture = path

        return path

    # ======================================================
    # CAPTURE CURRENT FRAME
    # ======================================================

    def capture_image(

        self,

        disease="Unknown",

        ai_level=0

    ):

        frame = self.get_current_frame()

        if frame is None:

            return None

        return self.save_frame(

            frame,

            disease,

            ai_level

        )

    # ======================================================
    # MIRROR IMAGE
    # ======================================================

    def mirror_frame(self, frame):

        if frame is None:

            return None

        return cv2.flip(
            frame,
            1
        )

    # ======================================================
    # ROTATE IMAGE
    # ======================================================

    def rotate_frame(

        self,

        frame,

        angle=90

    ):

        if frame is None:

            return None

        if angle == 90:

            return cv2.rotate(

                frame,

                cv2.ROTATE_90_CLOCKWISE

            )

        elif angle == 180:

            return cv2.rotate(

                frame,

                cv2.ROTATE_180

            )

        elif angle == 270:

            return cv2.rotate(

                frame,

                cv2.ROTATE_90_COUNTERCLOCKWISE

            )

        return frame

    # ======================================================
    # CAMERA INFORMATION
    # ======================================================

    def get_camera_info(self):

        return {

            "running": self.running,

            "width": self.width,

            "height": self.height,

            "fps": self.fps,

            "camera_index": self.camera_index,

            "last_capture": self.last_capture

        }
            # ======================================================
    # AUTO DETECT CAMERA
    # ======================================================

    def detect_camera(self, max_index=5):

        for index in range(max_index):

            if os.name == "nt":

                test = cv2.VideoCapture(
                    index,
                    cv2.CAP_DSHOW
                )

            else:

                test = cv2.VideoCapture(index)

            if test.isOpened():

                test.release()

                self.camera_index = index

                return index

            test.release()

        return None

    # ======================================================
    # SWITCH CAMERA
    # ======================================================

    def switch_camera(self, index):

        self.close_camera()

        self.camera_index = index

        return self.open_camera()

    # ======================================================
    # RESIZE FRAME
    # ======================================================

    def resize_frame(self, frame, width=640, height=360):

        if frame is None:

            return None

        return cv2.resize(
            frame,
            (width, height)
        )

    # ======================================================
    # ADJUST BRIGHTNESS
    # ======================================================

    def adjust_brightness(self, frame, value=20):

        if frame is None:

            return None

        return cv2.convertScaleAbs(
            frame,
            alpha=1,
            beta=value
        )

    # ======================================================
    # ADJUST CONTRAST
    # ======================================================

    def adjust_contrast(self, frame, alpha=1.15):

        if frame is None:

            return None

        return cv2.convertScaleAbs(
            frame,
            alpha=alpha,
            beta=0
        )

    # ======================================================
    # RESET CAMERA
    # ======================================================

    def reset(self):

        self.close_camera()

        self.current_frame = None

        self.last_capture = None

    # ======================================================
    # GET LAST CAPTURE
    # ======================================================

    def get_last_capture(self):

        return self.last_capture

    # ======================================================
    # TEST CAMERA
    # ======================================================

    def test_camera(self):

        if not self.open_camera():

            print("Unable to open camera.")

            return

        print("Camera opened successfully.")

        while True:

            frame = self.read_frame()

            if frame is None:
                continue

            cv2.imshow(
                "Camera Test",
                frame
            )

            key = cv2.waitKey(1)

            if key == 27:
                break


    def close_camera(self):

        self.running = False

        if self.cap is not None:

            self.cap.release()

            self.cap = None

    # ======================================================
    # CLEANUP
    # ======================================================

    def __del__(self):

        self.close_camera()
# ==========================================================
# GLOBAL CAMERA OBJECT
# ==========================================================

camera = CameraManager()

