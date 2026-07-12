# ==========================================================
# AgriVision AI
# Responsive GUI v3.0
# Raspberry Pi + Desktop
# ==========================================================

import os
import cv2
import customtkinter as ctk

from tkinter import (
    filedialog,
    messagebox,
    simpledialog
)

from PIL import (
    Image,
    ImageTk
)

from datetime import datetime

from camera import camera

from predictor import predict_image

from reports import (
    generate_pdf_report,
    generate_csv_report
)

from utils import (
    organize_image,
    create_project_folders
)

from language import (
    tr,
    set_language,
    SUPPORTED_LANGUAGES
)

# ==========================================================
# APPEARANCE
# ==========================================================

ctk.set_appearance_mode("Light")
ctk.set_default_color_theme("green")

# ==========================================================
# MAIN WINDOW
# ==========================================================

class AgriVisionApp(ctk.CTk):

    def __init__(self):

        super().__init__()

        # ------------------------------------------
        # Project folders
        # ------------------------------------------

        create_project_folders()

        # ------------------------------------------
        # Window
        # ------------------------------------------

        self.title("AgriVision AI")

        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()

        self.geometry(
            f"{screen_width}x{screen_height}+0+0"
        )

        self.minsize(1024,600)

        # Press F11 to toggle fullscreen

        self.bind(

            "<F11>",

            lambda e:

            self.attributes(

                "-fullscreen",

                not self.attributes("-fullscreen")

            )

        )

        # ESC exits fullscreen

        self.bind(

            "<Escape>",

            lambda e:

            self.attributes(

                "-fullscreen",

                False

            )

        )

        # ------------------------------------------
        # Responsive Grid
        # ------------------------------------------

        self.grid_columnconfigure(
            0,
            weight=1
        )

        self.grid_rowconfigure(
            0,
            weight=0
        )   # Top Bar

        self.grid_rowconfigure(
            1,
            weight=0
        )   # Farmer Panel

        self.grid_rowconfigure(
            2,
            weight=1
        )   # Main Area

        self.grid_rowconfigure(
            3,
            weight=0
        )   # Toolbar

        self.grid_rowconfigure(
            4,
            weight=0
        )   # Status Bar

        # ------------------------------------------
        # Screen Scaling
        # ------------------------------------------

        width = self.winfo_screenwidth()

        if width <= 1024:

            self.preview_width = 430
            self.preview_height = 250

            self.button_height = 42

            self.title_font = (
                "Arial",
                22,
                "bold"
            )

            self.header_font = (
                "Arial",
                14,
                "bold"
            )

            self.text_font = (
                "Arial",
                12
            )

        elif width <= 1366:

            self.preview_width = 560
            self.preview_height = 320

            self.button_height = 48

            self.title_font = (
                "Arial",
                24,
                "bold"
            )

            self.header_font = (
                "Arial",
                15,
                "bold"
            )

            self.text_font = (
                "Arial",
                13
            )

        else:

            self.preview_width = 720
            self.preview_height = 405

            self.button_height = 55

            self.title_font = (
                "Arial",
                28,
                "bold"
            )

            self.header_font = (
                "Arial",
                16,
                "bold"
            )

            self.text_font = (
                "Arial",
                14
            )

        # ------------------------------------------
        # Colors
        # ------------------------------------------

        self.primary_color = "#2E7D32"

        self.success_color = "#4CAF50"

        self.warning_color = "#FB8C00"

        self.error_color = "#D32F2F"

        # ------------------------------------------
        # Variables
        # ------------------------------------------

        self.results = []

        self.camera_running = False

        self.current_frame = None

        self.countdown_running = False

        self.current_language = "English"

        self.photo_cache = {}

        self.thumbnail_cache = {}
        self.photo_cache = {}

        # ------------------------------------------
        # Build GUI
        # ------------------------------------------

        self.build_ui()

        # ------------------------------------------
        # Close Event
        # ------------------------------------------

        self.protocol(

            "WM_DELETE_WINDOW",

            self.on_close

        )
        
        # ==========================================================
    # BUILD UI
    # ==========================================================

    def build_ui(self):

        self.build_topbar()

        self.build_farmer_panel()

        self.build_main_panel()

        self.build_bottom_panel()


    # ==========================================================
    # TOP BAR
    # ==========================================================

    def build_topbar(self):

        self.topbar = ctk.CTkFrame(
            self,
            corner_radius=0,
            height=60
        )

        self.topbar.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=0,
            pady=0
        )

        self.topbar.grid_columnconfigure(0, weight=1)
        self.topbar.grid_columnconfigure(1, weight=0)

        # -----------------------------
        # LEFT
        # -----------------------------

        self.left_top = ctk.CTkFrame(
            self.topbar,
            fg_color="transparent"
        )

        self.left_top.grid(
            row=0,
            column=0,
            sticky="w",
            padx=15,
            pady=10
        )

        self.logo_label = ctk.CTkLabel(

            self.left_top,

            text="🌾",

            font=("Arial",30)

        )

        self.logo_label.grid(
            row=0,
            column=0,
            padx=(0,10)
        )

        self.title_label = ctk.CTkLabel(

            self.left_top,

            text="AgriVision AI",

            font=self.title_font

        )

        self.title_label.grid(
            row=0,
            column=1
        )

        self.version_label = ctk.CTkLabel(

            self.left_top,

            text="Version 3.0",

            text_color="gray",

            font=self.text_font

        )

        self.version_label.grid(
            row=0,
            column=2,
            padx=10
        )

        # -----------------------------
        # RIGHT
        # -----------------------------

        self.right_top = ctk.CTkFrame(
            self.topbar,
            fg_color="transparent"
        )

        self.right_top.grid(
            row=0,
            column=1,
            sticky="e",
            padx=15
        )

        self.language_menu = ctk.CTkOptionMenu(

            self.right_top,

            values=list(SUPPORTED_LANGUAGES.keys()),

            width=150,

            command=self.change_language

        )

        self.language_menu.grid(
            row=0,
            column=0,
            padx=4
        )

        self.language_menu.set("English")

        self.theme_menu = ctk.CTkOptionMenu(

            self.right_top,

            values=["Light","Dark"],

            width=110,

            command=self.change_theme

        )

        self.theme_menu.grid(
            row=0,
            column=1,
            padx=4
        )

        self.theme_menu.set("Light")

        self.settings_button = ctk.CTkButton(

            self.right_top,

            text="⚙ Settings",

            width=120,

            command=self.open_settings

        )

        self.settings_button.grid(
            row=0,
            column=2,
            padx=4
        )


    # ==========================================================
    # FARMER PANEL
    # ==========================================================

    def build_farmer_panel(self):

        self.info_frame = ctk.CTkFrame(self)

        self.info_frame.grid(

            row=1,

            column=0,

            sticky="ew",

            padx=12,

            pady=(8,5)

        )

        self.info_frame.grid_columnconfigure(
            0,
            weight=1
        )

        self.info_frame.grid_columnconfigure(
            1,
            weight=0
        )

        # -------------------------------------
        # LEFT
        # -------------------------------------

        self.info_left = ctk.CTkFrame(

            self.info_frame,

            fg_color="transparent"

        )

        self.info_left.grid(

            row=0,

            column=0,

            sticky="ew",

            padx=10,

            pady=10

        )

        self.info_left.grid_columnconfigure(
            0,
            weight=1
        )

        self.info_left.grid_columnconfigure(
            1,
            weight=1
        )

        self.farmer_entry = ctk.CTkEntry(

            self.info_left,

            placeholder_text="Farmer Name"

        )

        self.farmer_entry.grid(

            row=0,

            column=0,

            sticky="ew",

            padx=5,

            pady=5

        )

        self.location_entry = ctk.CTkEntry(

            self.info_left,

            placeholder_text="Farm Location"

        )

        self.location_entry.grid(

            row=0,

            column=1,

            sticky="ew",

            padx=5,

            pady=5

        )

        self.variety_entry = ctk.CTkEntry(

            self.info_left,

            placeholder_text="Rice Variety"

        )

        self.variety_entry.grid(

            row=1,

            column=0,

            sticky="ew",

            padx=5,

            pady=5

        )

        self.notes_entry = ctk.CTkEntry(

            self.info_left,

            placeholder_text="Notes"

        )

        self.notes_entry.grid(

            row=1,

            column=1,

            sticky="ew",

            padx=5,

            pady=5

        )

        # -------------------------------------
        # RIGHT
        # -------------------------------------

        self.info_right = ctk.CTkFrame(

            self.info_frame,

            fg_color="transparent"

        )

        self.info_right.grid(

            row=0,

            column=1,

            padx=15,

            sticky="e"

        )

        self.date_title = ctk.CTkLabel(

            self.info_right,

            text="Date",

            font=self.header_font

        )

        self.date_title.grid(
            row=0,
            column=0
        )

        self.date_label = ctk.CTkLabel(

            self.info_right,

            text="",

            font=self.text_font

        )

        self.date_label.grid(
            row=1,
            column=0
        )

        self.time_title = ctk.CTkLabel(

            self.info_right,

            text="Time",

            font=self.header_font

        )

        self.time_title.grid(
            row=2,
            column=0,
            pady=(10,0)
        )

        self.time_label = ctk.CTkLabel(

            self.info_right,

            text="",

            font=self.text_font

        )

        self.time_label.grid(
            row=3,
            column=0
        )

        self.update_clock()


    # ==========================================================
    # LIVE CLOCK
    # ==========================================================

    def update_clock(self):

        now = datetime.now()

        self.date_label.configure(

            text=now.strftime("%B %d, %Y")

        )

        self.time_label.configure(

            text=now.strftime("%I:%M:%S %p")

        )

        self.after(

            1000,

            self.update_clock

        )
        # ==========================================================
    # MAIN DASHBOARD
    # ==========================================================

    def build_main_panel(self):

        self.main_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.main_frame.grid(
            row=2,
            column=0,
            sticky="nsew",
            padx=12,
            pady=5
        )

        self.main_frame.grid_rowconfigure(
            0,
            weight=1
        )

        # Left side larger than right

        self.main_frame.grid_columnconfigure(
            0,
            weight=3
        )

        self.main_frame.grid_columnconfigure(
            1,
            weight=2
        )

        # -------------------------------------
        # LEFT PANEL
        # -------------------------------------

        self.left_panel = ctk.CTkFrame(
            self.main_frame,
            corner_radius=10
        )

        self.left_panel.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0,6)
        )

        self.left_panel.grid_rowconfigure(
            1,
            weight=1
        )

        self.left_panel.grid_columnconfigure(
            0,
            weight=1
        )

        # -------------------------------------
        # RIGHT PANEL
        # -------------------------------------

        self.right_panel = ctk.CTkFrame(
            self.main_frame,
            corner_radius=10
        )

        self.right_panel.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=(6,0)
        )

        self.right_panel.grid_rowconfigure(
            1,
            weight=1
        )

        self.right_panel.grid_columnconfigure(
            0,
            weight=1
        )

        # -------------------------------------
        # BUILD PANELS
        # -------------------------------------

        self.build_camera_panel()

        self.build_results_panel()
        
        # ==========================================================
    # CAMERA PANEL
    # ==========================================================

    def build_camera_panel(self):

        # -------------------------------------
        # TITLE
        # -------------------------------------

        self.camera_title = ctk.CTkLabel(

            self.left_panel,

            text="📷 Live Camera",

            font=self.title_font

        )

        self.camera_title.grid(

            row=0,

            column=0,

            pady=(12,8)

        )

        # -------------------------------------
        # Camera Preview
        # -------------------------------------

        self.camera_preview = ctk.CTkLabel(

            self.left_panel,

            text="Camera is OFF",

            width=self.preview_width,

            height=self.preview_height,

            corner_radius=10,

            fg_color="#2F2F2F",

            text_color="white",

            font=self.header_font

        )

        self.camera_preview.grid(

            row=1,

            column=0,

            sticky="nsew",

            padx=12,

            pady=5

        )

        # -------------------------------------
        # Countdown
        # -------------------------------------

        self.countdown_label = ctk.CTkLabel(

            self.left_panel,

            text="",

            text_color="red",

            font=("Arial",40,"bold")

        )

        self.countdown_label.grid(

            row=2,

            column=0,

            pady=(0,6)

        )

        # -------------------------------------
        # Camera Controls
        # -------------------------------------

        self.controls_frame = ctk.CTkFrame(

            self.left_panel,

            fg_color="transparent"

        )

        self.controls_frame.grid(

            row=3,

            column=0,

            sticky="ew",

            padx=12,

            pady=8

        )

        for i in range(4):
            self.controls_frame.grid_columnconfigure(
                i,
                weight=1
            )

        self.camera_button = ctk.CTkButton(

            self.controls_frame,

            text="📷 ON",

            height=self.button_height,

            command=self.toggle_camera

        )

        self.camera_button.grid(

            row=0,

            column=0,

            sticky="ew",

            padx=3

        )

        self.capture_button = ctk.CTkButton(

            self.controls_frame,

            text="📸 Capture",

            height=self.button_height,

            state="disabled",

            command=self.capture_leaf

        )

        self.capture_button.grid(

            row=0,

            column=1,

            sticky="ew",

            padx=3

        )

        self.upload_button = ctk.CTkButton(

            self.controls_frame,

            text="📂 Upload",

            height=self.button_height,

            command=self.upload_images

        )

        self.upload_button.grid(

            row=0,

            column=2,

            sticky="ew",

            padx=3

        )

        self.clear_camera_button = ctk.CTkButton(

            self.controls_frame,

            text="🧹 Clear",

            height=self.button_height,

            command=self.clear_camera

        )

        self.clear_camera_button.grid(

            row=0,

            column=3,

            sticky="ew",

            padx=3

        )
        # ==========================================================
    # RESULTS PANEL
    # ==========================================================

    def build_results_panel(self):

        # -----------------------------------------
        # Layout
        # -----------------------------------------

        self.right_panel.grid_rowconfigure(2, weight=1)
        self.right_panel.grid_columnconfigure(0, weight=1)

        # -----------------------------------------
        # Title
        # -----------------------------------------

        self.results_title = ctk.CTkLabel(
            self.right_panel,
            text="🌾 Analysis Results",
            font=self.title_font
        )

        self.results_title.grid(
            row=0,
            column=0,
            pady=(12,6)
        )

        # -----------------------------------------
        # Header
        # -----------------------------------------

        self.header_frame = ctk.CTkFrame(
            self.right_panel
        )

        self.header_frame.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=8,
            pady=(0,4)
        )

        headers = [
            "Image",
            "Disease",
            "Age",
            "AI",
            "Confidence",
            "",
            ""
        ]

        weights = [1,3,1,1,2,1,1]

        for i in range(len(headers)):

            self.header_frame.grid_columnconfigure(
                i,
                weight=weights[i]
            )

            lbl = ctk.CTkLabel(
                self.header_frame,
                text=headers[i],
                font=self.header_font
            )

            lbl.grid(
                row=0,
                column=i,
                padx=3,
                pady=5,
                sticky="ew"
            )

        # -----------------------------------------
        # Scrollable Results
        # -----------------------------------------

        self.results_scroll = ctk.CTkScrollableFrame(
            self.right_panel
        )

        self.results_scroll.grid(
            row=2,
            column=0,
            sticky="nsew",
            padx=8,
            pady=5
        )

        self.results_scroll.grid_columnconfigure(
            0,
            weight=1
        )

        # -----------------------------------------
        # Summary
        # -----------------------------------------

        self.summary_frame = ctk.CTkFrame(
            self.right_panel
        )

        self.summary_frame.grid(
            row=3,
            column=0,
            sticky="ew",
            padx=8,
            pady=(4,8)
        )

        self.summary_frame.grid_columnconfigure(
            0,
            weight=1
        )

        self.total_label = ctk.CTkLabel(
            self.summary_frame,
            text="Total Leaves : 0",
            font=self.header_font
        )

        self.total_label.grid(
            row=0,
            column=0,
            sticky="w",
            padx=10,
            pady=(8,2)
        )

        # -----------------------------------------
        # Farm Health
        # -----------------------------------------

        self.health_progress = ctk.CTkProgressBar(
            self.summary_frame,
            height=18
        )

        self.health_progress.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=10,
            pady=(4,2)
        )

        self.health_progress.set(1)

        self.health_label = ctk.CTkLabel(
            self.summary_frame,
            text="Farm Health : 100%",
            font=self.text_font
        )

        self.health_label.grid(
            row=2,
            column=0,
            pady=(2,6)
        )

        # -----------------------------------------
        # Session Summary
        # -----------------------------------------

        self.summary_box = ctk.CTkTextbox(
            self.summary_frame,
            height=130
        )

        self.summary_box.grid(
            row=3,
            column=0,
            sticky="ew",
            padx=10,
            pady=(2,10)
        )

        self.summary_box.insert(
            "1.0",
            "No leaves analyzed."
        )

        self.summary_box.configure(
            state="disabled"
        )
        
        # ==========================================================
    # ADD RESULT ROW
    # ==========================================================

    def add_result_row(self, item, index):

        row = ctk.CTkFrame(
            self.results_scroll
        )

        row.grid(
            row=index,
            column=0,
            sticky="ew",
            padx=3,
            pady=3
        )

        row.grid_columnconfigure(0, weight=1)
        row.grid_columnconfigure(1, weight=3)
        row.grid_columnconfigure(2, weight=1)
        row.grid_columnconfigure(3, weight=1)
        row.grid_columnconfigure(4, weight=2)
        row.grid_columnconfigure(5, weight=1)
        row.grid_columnconfigure(6, weight=1)

        # Thumbnail placeholder

       # -----------------------------------------
        # Thumbnail
        # -----------------------------------------

        try:

            img = Image.open(item["image_path"])

            img.thumbnail((60, 60))

            photo = ImageTk.PhotoImage(img)

            # Keep a reference so Python doesn't
            # garbage collect the image
            self.photo_cache[index] = photo

            thumb = ctk.CTkLabel(

                row,

                image=photo,

                text=""

            )

        except Exception:

            thumb = ctk.CTkLabel(

                row,

                text="No Image"

            )

        thumb.grid(

            row=0,

            column=0,

            padx=5,

            pady=3

        )

        disease = ctk.CTkLabel(
            row,
            text=item["disease"]
        )

        disease.grid(
            row=0,
            column=1,
            sticky="w",
            padx=5
        )

        age = ctk.CTkLabel(
            row,
            text=f"{item['crop_age_days']} d"
        )

        age.grid(
            row=0,
            column=2
        )

        # -----------------------------
        # AI Level (1-9)
        # -----------------------------

        ai_label = ctk.CTkLabel(

            row,

            text=f"{item['level']}/9",

            font=("Arial", 12, "bold"),

            text_color="blue"

        )

        ai_label.grid(

            row=0,

            column=3,

            padx=5

        )

       # -----------------------------
        # Confidence
        # -----------------------------

        confidence_label = ctk.CTkLabel(

            row,

            text=f"{item['confidence']:.2f}%",

            font=("Arial",12)

        )

        confidence_label.grid(

            row=0,

            column=4,

            padx=5

        )

        edit = ctk.CTkButton(
            row,
            text="✏",
            width=35,
            command=lambda:self.edit_age(index)
        )

        edit.grid(
            row=0,
            column=5,
            padx=2
        )

        delete = ctk.CTkButton(
            row,
            text="🗑",
            width=35,
            fg_color="red",
            hover_color="#AA0000",
            command=lambda:self.remove_leaf(index)
        )

        delete.grid(
            row=0,
            column=6,
            padx=2
        )
    # ==========================================================
    # BOTTOM TOOLBAR
    # ==========================================================

    def build_bottom_panel(self):

        # ------------------------------------------------------
        # TOOLBAR
        # ------------------------------------------------------

        self.toolbar = ctk.CTkFrame(self)

        self.toolbar.grid(
            row=3,
            column=0,
            sticky="ew",
            padx=10,
            pady=(4,4)
        )

        for i in range(8):
            self.toolbar.grid_columnconfigure(i, weight=1)

        # ------------------------------------------------------
        # Camera
        # ------------------------------------------------------

        self.camera_button = ctk.CTkButton(

            self.toolbar,

            text="📷 Camera",

            height=self.button_height,

            command=self.toggle_camera

        )

        self.camera_button.grid(

            row=0,

            column=0,

            sticky="ew",

            padx=3,

            pady=6

        )

        # ------------------------------------------------------
        # Capture
        # ------------------------------------------------------

        self.capture_button = ctk.CTkButton(

            self.toolbar,

            text="📸 Capture",

            height=self.button_height,

            state="disabled",

            command=self.capture_leaf

        )

        self.capture_button.grid(

            row=0,

            column=1,

            sticky="ew",

            padx=3,

            pady=6

        )

        # ------------------------------------------------------
        # Upload
        # ------------------------------------------------------

        self.upload_button = ctk.CTkButton(

            self.toolbar,

            text="📂 Upload",

            height=self.button_height,

            command=self.upload_images

        )

        self.upload_button.grid(

            row=0,

            column=2,

            sticky="ew",

            padx=3,

            pady=6

        )

        # ------------------------------------------------------
        # PDF
        # ------------------------------------------------------

        self.pdf_button = ctk.CTkButton(

            self.toolbar,

            text="📄 PDF",

            height=self.button_height,

            command=self.generate_pdf

        )

        self.pdf_button.grid(

            row=0,

            column=3,

            sticky="ew",

            padx=3,

            pady=6

        )

        # ------------------------------------------------------
        # CSV
        # ------------------------------------------------------

        self.csv_button = ctk.CTkButton(

            self.toolbar,

            text="📊 CSV",

            height=self.button_height,

            command=self.generate_csv

        )

        self.csv_button.grid(

            row=0,

            column=4,

            sticky="ew",

            padx=3,

            pady=6

        )

        # ------------------------------------------------------
        # Export
        # ------------------------------------------------------

        self.export_button = ctk.CTkButton(

            self.toolbar,

            text="📦 Export",

            height=self.button_height,

            command=self.export_all

        )

        self.export_button.grid(

            row=0,

            column=5,

            sticky="ew",

            padx=3,

            pady=6

        )

        # ------------------------------------------------------
        # Clear
        # ------------------------------------------------------

        self.clear_button = ctk.CTkButton(

            self.toolbar,

            text="🗑 Clear",

            fg_color="#D32F2F",

            hover_color="#B71C1C",

            height=self.button_height,

            command=self.clear_all

        )

        self.clear_button.grid(

            row=0,

            column=6,

            sticky="ew",

            padx=3,

            pady=6

        )

        # ------------------------------------------------------
        # Exit
        # ------------------------------------------------------

        self.exit_button = ctk.CTkButton(

            self.toolbar,

            text="🚪 Exit",

            fg_color="#616161",

            hover_color="#424242",

            height=self.button_height,

            command=self.on_close

        )

        self.exit_button.grid(

            row=0,

            column=7,

            sticky="ew",

            padx=3,

            pady=6

        )

        # ------------------------------------------------------
        # STATUS BAR
        # ------------------------------------------------------

        self.status_frame = ctk.CTkFrame(

            self,

            corner_radius=0,

            height=32

        )

        self.status_frame.grid(

            row=4,

            column=0,

            sticky="ew"

        )

        self.status_frame.grid_columnconfigure(
            0,
            weight=1
        )

        self.status_frame.grid_columnconfigure(
            1,
            weight=0
        )

        self.status_label = ctk.CTkLabel(

            self.status_frame,

            text="🟢 Ready",

            anchor="w",

            font=self.text_font

        )

        self.status_label.grid(

            row=0,

            column=0,

            sticky="w",

            padx=10,

            pady=4

        )

        self.device_label = ctk.CTkLabel(

            self.status_frame,

            text="Device: Desktop",

            font=self.text_font

        )

        self.device_label.grid(

            row=0,

            column=1,

            sticky="e",

            padx=10

        )
        
        # ==========================================================
    # STATUS
    # ==========================================================

    def set_status(self, text):

        self.status_label.configure(
            text=text
        )


    # ==========================================================
    # CAMERA BUTTON
    # ==========================================================

    def toggle_camera(self):

        if self.camera_running:

            self.close_camera()

            self.camera_button.configure(
                text="📷 Camera"
            )

            self.capture_button.configure(
                state="disabled"
            )

            self.set_status(
                "🔴 Camera Stopped"
            )

        else:

            self.open_camera()

            self.camera_button.configure(
                text="⛔ Stop Camera"
            )

            self.capture_button.configure(
                state="normal"
            )

            self.set_status(
                "🟢 Camera Running"
            )
            
            # ==========================================================
    # CAMERA FUNCTIONS
    # ==========================================================

    def toggle_camera(self):

        if self.camera_running:

            self.stop_camera()

        else:

            self.start_camera()


    # ==========================================================
    # START CAMERA
    # ==========================================================

    def start_camera(self):

        if camera.open_camera():

            self.camera_running = True

            self.camera_button.configure(
                text="⛔ Stop Camera"
            )

            self.capture_button.configure(
                state="normal"
            )

            self.set_status(
                "🟢 Camera Running"
            )

            self.update_camera()

        else:

            messagebox.showerror(
                "Camera",
                "Unable to open camera."
            )


    # ==========================================================
    # STOP CAMERA
    # ==========================================================

    def stop_camera(self):

        self.camera_running = False

        camera.close_camera()

        self.camera_preview.configure(

            image=None,

            text="Camera is OFF"

        )

        self.camera_button.configure(

            text="📷 Camera"

        )

        self.capture_button.configure(

            state="disabled"

        )

        self.set_status(

            "🔴 Camera Stopped"

        )


    # ==========================================================
    # LIVE CAMERA
    # ==========================================================

    def update_camera(self):

        if not self.camera_running:

            return

        frame = camera.read_frame()

        if frame is not None:

            frame = camera.mirror_frame(frame)

            self.current_frame = frame.copy()

            rgb = cv2.cvtColor(

                frame,

                cv2.COLOR_BGR2RGB

            )

            image = Image.fromarray(rgb)

            image = image.resize(

                (

                    self.preview_width,

                    self.preview_height

                )

            )

            photo = ctk.CTkImage(

                light_image=image,

                dark_image=image,

                size=(

                    self.preview_width,

                    self.preview_height

                )

            )

            self.camera_preview.configure(

                image=photo,

                text=""

            )

            self.camera_preview.image = photo

        self.after(

            15,

            self.update_camera

        )


    # ==========================================================
    # CAPTURE
    # ==========================================================

    def capture_leaf(self):

        if self.countdown_running:

            return

        if self.current_frame is None:

            return

        self.countdown_running = True

        self.start_countdown(3)


    # ==========================================================
    # COUNTDOWN
    # ==========================================================

    def start_countdown(self, seconds):

        if seconds > 0:

            self.countdown_label.configure(

                text=str(seconds)

            )

            self.after(

                1000,

                lambda:

                self.start_countdown(

                    seconds - 1

                )

            )

        else:

            self.countdown_label.configure(

                text=""

            )

            self.countdown_running = False

            self.save_capture()
            
            # ==========================================================
    # SAVE IMAGE
    # ==========================================================

    def save_capture(self):

        if self.current_frame is None:

            return

        temp_path = camera.save_frame(

            self.current_frame,

            "Unknown",

            0

        )

        if temp_path is None:

            messagebox.showerror(

                "Error",

                "Unable to save image."

            )

            return

        prediction = predict_image(

            temp_path

        )

        final_path = organize_image(

            temp_path,

            prediction["disease"],

            prediction["level"],

            prediction["confidence"]

        )

        result = {

            "image_path": final_path,

            "crop_age_days": 30,

            "disease": prediction["disease"],

            "confidence": prediction["confidence"],

            "level": prediction["level"]

        }

        self.results.append(

            result

        )

        self.refresh_table()

        self.set_status(

            f"Detected: {prediction['disease']}"

        )
        
    # ==========================================================
    # CLEAR CAMERA
    # ==========================================================

    def clear_camera(self):

        self.camera_preview.configure(

            image=None,

            text="Camera is OFF"

        )
    # ==========================================================
    # UPLOAD MULTIPLE IMAGES
    # ==========================================================

    def upload_images(self):

        filetypes = [

            ("Image Files", "*.jpg *.jpeg *.png *.bmp *.webp")

        ]

        image_paths = filedialog.askopenfilenames(

            title="Select Rice Leaf Images",

            filetypes=filetypes

        )

        if not image_paths:

            return

        self.set_status("Analyzing images...")

        success = 0

        for image_path in image_paths:

            try:

                prediction = predict_image(image_path)

                result = {

                    "image_path": image_path,

                    "crop_age_days": 30,

                    "disease": prediction["disease"],

                    "confidence": prediction["confidence"],

                    "level": prediction["level"]

                }

                self.results.append(result)

                success += 1

            except Exception as e:

                print(e)

        self.refresh_table()

        self.set_status(

            f"{success} image(s) analyzed."

        )
        
        # ==========================================================
    # REFRESH TABLE
    # ==========================================================

    def refresh_table(self):

        for widget in self.results_scroll.winfo_children():

            widget.destroy()

        self.photo_cache.clear()

        disease_summary = {}

        healthy = 0

        for index, item in enumerate(self.results):

            self.add_result_row(

                item,

                index

            )

            disease = item["disease"]

            disease_summary[disease] = disease_summary.get(

                disease,

                0

            ) + 1

            if disease.lower() == "healthy":

                healthy += 1

        total = len(self.results)

        self.total_label.configure(

            text=f"Total Leaves : {total}"

        )

        if total == 0:

            health = 100

        else:

            health = round(

                healthy / total * 100

            )

        self.health_progress.set(

            health / 100

        )

        self.health_label.configure(

            text=f"Farm Health : {health}%"

        )

        self.summary_box.configure(

            state="normal"

        )

        self.summary_box.delete(

            "1.0",

            "end"

        )

        if total == 0:

            self.summary_box.insert(

                "1.0",

                "No leaves analyzed."

            )

        else:

            for disease, count in sorted(

                disease_summary.items()

            ):

                self.summary_box.insert(

                    "end",

                    f"{disease}: {count}\n"

                )

        self.summary_box.configure(

            state="disabled"

        )
    
        # ==========================================================
    # EDIT AGE
    # ==========================================================

    def edit_age(self, index):

        value = simpledialog.askinteger(

            "Crop Age",

            "Enter crop age (days):",

            initialvalue=self.results[index]["crop_age_days"],

            minvalue=1,

            maxvalue=365

        )

        if value is None:

            return

        self.results[index]["crop_age_days"] = value

        self.refresh_table()
        
    # ==========================================================
    # DELETE LEAF
    # ==========================================================

    def remove_leaf(self, index):

        answer = messagebox.askyesno(

            "Delete",

            "Remove this leaf?"

        )

        if not answer:

            return

        del self.results[index]

        self.refresh_table()

        self.set_status(

            "Leaf removed."

        )
        
    # ==========================================================
    # CLEAR SESSION
    # ==========================================================

    def clear_all(self):

        answer = messagebox.askyesno(

            "Clear",

            "Delete all analyzed leaves?"

        )

        if not answer:

            return

        self.results.clear()

        self.refresh_table()

        self.set_status(

            "Session cleared."

        )
        
        # ==========================================================
    # FARM HEALTH
    # ==========================================================

    def calculate_farm_health(self):

        if len(self.results) == 0:

            return 100

        healthy = 0

        for item in self.results:

            if item["disease"].lower() == "healthy":

                healthy += 1

        return round(

            healthy / len(self.results) * 100

        )
    # ==========================================================
    # SESSION INFORMATION
    # ==========================================================

    def get_session_information(self):

        return {

            "farmer": self.farmer_entry.get(),

            "location": self.location_entry.get(),

            "variety": self.variety_entry.get(),

            "notes": self.notes_entry.get(),

            "date": datetime.now().strftime("%B %d, %Y"),

            "time": datetime.now().strftime("%I:%M:%S %p")

        }
    # ==========================================================
    # PDF REPORT
    # ==========================================================

    def generate_pdf(self):

        if not self.results:

            messagebox.showwarning(

                "No Data",

                "No analyzed leaves."

            )

            return

        session = self.get_session_information()

        pdf = generate_pdf_report(

            self.results,

            session

        )

        messagebox.showinfo(

            "Success",

            f"PDF Report Saved\n\n{pdf}"

        )

        self.set_status(

            "PDF Report Generated"

        )
        
    # ==========================================================
    # CSV REPORT
    # ==========================================================

    def generate_csv(self):

        if not self.results:

            messagebox.showwarning(

                "No Data",

                "No analyzed leaves."

            )

            return

        session = self.get_session_information()

        csv = generate_csv_report(

            self.results,

            session

        )

        messagebox.showinfo(

            "Success",

            f"CSV Report Saved\n\n{csv}"

        )

        self.set_status(

            "CSV Report Generated"

        )
        
    # ==========================================================
    # EXPORT ALL
    # ==========================================================

    def export_all(self):

        self.generate_pdf()

        self.generate_csv()
    # ==========================================================
    # LANGUAGE
    # ==========================================================

    def change_language(self, language):

        self.current_language = language

        set_language(language)

        self.set_status(

            f"Language changed to {language}"

        )
        
    # ==========================================================
    # THEME
    # ==========================================================

    def change_theme(self, theme):

        ctk.set_appearance_mode(theme)

        self.set_status(

            f"{theme} mode enabled."

        )
        
    # ==========================================================
    # SETTINGS
    # ==========================================================

    def open_settings(self):

        messagebox.showinfo(

            "Settings",

            "AgriVision AI\n\n"

            "Version 3.0\n"

            "Rice Disease Detection\n\n"

            "Developer:\n"

            "AgriVision AI Team"

        )
        
    # ==========================================================
    # STATUS
    # ==========================================================

    def set_status(self, text):

        self.status_label.configure(

            text=text

        )

        self.update_idletasks()
    # ==========================================================
    # CLOSE
    # ==========================================================

    def on_close(self):

        try:

            if self.camera_running:

                camera.close_camera()

        except:

            pass

        self.destroy()
        
    # ==========================================================
    # APPLICATION ENTRY
    # ==========================================================

    if __name__ == "__main__":

        app = AgriVisionApp()

        app.mainloop()