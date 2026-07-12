"""
==========================================================
AgriVision AI
Utility Module
Version 2.0
==========================================================
"""

import os
import shutil
import platform

from datetime import datetime

# ==========================================================
# PROJECT FOLDERS
# ==========================================================

PROJECT_FOLDERS = [

    "captured_images",

    "reports",

    "reports/pdf",

    "reports/csv",

    "models",

    "logs"

]

# ==========================================================
# CREATE PROJECT FOLDERS
# ==========================================================

def create_project_folders():

    for folder in PROJECT_FOLDERS:

        os.makedirs(

            folder,

            exist_ok=True

        )

# ==========================================================
# TODAY FOLDER
# ==========================================================

def today_folder():

    today = datetime.now().strftime(

        "%Y-%m-%d"

    )

    folder = os.path.join(

        "captured_images",

        today

    )

    os.makedirs(

        folder,

        exist_ok=True

    )

    return folder

# ==========================================================
# SAFE FILENAME
# ==========================================================

def sanitize_filename(text):

    invalid = [

        "\\",

        "/",

        ":",

        "*",

        "?",

        "\"",

        "<",

        ">",

        "|"

    ]

    text = str(text)

    for char in invalid:

        text = text.replace(

            char,

            "_"

        )

    return text.strip()

# ==========================================================
# IMAGE NAME
# ==========================================================

def image_filename(

    disease,

    ai_level,

    confidence

):

    disease = sanitize_filename(

        disease

    )

    timestamp = datetime.now().strftime(

        "%Y%m%d_%H%M%S"

    )

    return (

        f"{disease}"

        f"_AI{ai_level}"

        f"_{confidence:.2f}"

        f"_{timestamp}.jpg"

    )

# ==========================================================
# ORGANIZE IMAGE
# ==========================================================

def organize_image(

    image_path,

    disease,

    ai_level,

    confidence

):

    day_folder = today_folder()

    disease_folder = os.path.join(

        day_folder,

        sanitize_filename(

            disease

        )

    )

    os.makedirs(

        disease_folder,

        exist_ok=True

    )

    filename = image_filename(

        disease,

        ai_level,

        confidence

    )

    destination = os.path.join(

        disease_folder,

        filename

    )

    shutil.move(

        image_path,

        destination

    )

    return destination

# ==========================================================
# DELETE FILE
# ==========================================================

def delete_file(path):

    if os.path.exists(path):

        os.remove(path)

        return True

    return False

# ==========================================================
# DELETE FOLDER CONTENTS
# ==========================================================

def clear_folder(folder):

    if not os.path.exists(folder):

        return

    for item in os.listdir(folder):

        path = os.path.join(

            folder,

            item

        )

        if os.path.isdir(path):

            shutil.rmtree(path)

        else:

            os.remove(path)

# ==========================================================
# DATE
# ==========================================================

def current_date():

    return datetime.now().strftime(

        "%B %d, %Y"

    )

# ==========================================================
# TIME
# ==========================================================

def current_time():

    return datetime.now().strftime(

        "%I:%M:%S %p"

    )

# ==========================================================
# DATETIME
# ==========================================================

def current_datetime():

    return datetime.now().strftime(

        "%Y-%m-%d %H:%M:%S"

    )

# ==========================================================
# RASPBERRY PI
# ==========================================================

def is_raspberry_pi():

    return platform.machine().startswith(

        "arm"

    )

# ==========================================================
# SYSTEM INFO
# ==========================================================

def system_information():

    return {

        "os": platform.system(),

        "release": platform.release(),

        "machine": platform.machine(),

        "processor": platform.processor(),

        "raspberry_pi": is_raspberry_pi()

    }

# ==========================================================
# FILE SIZE
# ==========================================================

def file_size(path):

    if not os.path.exists(path):

        return 0

    return round(

        os.path.getsize(path) /

        (1024*1024),

        2

    )

# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    create_project_folders()

    print()

    print(system_information())

    print()

    print(current_datetime())