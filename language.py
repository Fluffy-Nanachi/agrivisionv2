"""
==========================================================
AgriVision AI
Language Module
Version 2.0
==========================================================
"""

# ==========================================================
# CURRENT LANGUAGE
# ==========================================================

CURRENT_LANGUAGE = "en"

# ==========================================================
# SUPPORTED LANGUAGES
# ==========================================================

SUPPORTED_LANGUAGES = {

    "English": "en",

    "Filipino": "fil",

    "Cebuano": "ceb",

    "Ilocano": "ilo",

    "Kapampangan": "pam"

}

# ==========================================================
# TRANSLATIONS
# ==========================================================

TRANSLATIONS = {

    "en": {

        "app_title": "AgriVision AI",

        "open_camera": "Open Camera",

        "capture": "Capture",

        "upload": "Upload",

        "export_pdf": "Export PDF",

        "export_csv": "Export CSV",

        "export_all": "Export All",

        "clear": "Clear",

        "exit": "Exit",

        "settings": "Settings",

        "farmer_name": "Farmer Name",

        "farm_location": "Farm Location",

        "rice_variety": "Rice Variety",

        "notes": "Notes",

        "crop_age": "Crop Age",

        "camera": "Camera",

        "connected": "Connected",

        "offline": "Offline",

        "healthy": "Healthy",

        "farm_health": "Farm Health",

        "language": "Language",

        "theme": "Theme"

    },

    "fil": {

        "app_title": "AgriVision AI",

        "open_camera": "Buksan ang Camera",

        "capture": "Kuhanan",

        "upload": "Mag-upload",

        "export_pdf": "I-export ang PDF",

        "export_csv": "I-export ang CSV",

        "export_all": "I-export Lahat",

        "clear": "Linisin",

        "exit": "Lumabas",

        "settings": "Mga Setting",

        "farmer_name": "Pangalan ng Magsasaka",

        "farm_location": "Lokasyon ng Bukid",

        "rice_variety": "Uri ng Palay",

        "notes": "Mga Tala",

        "crop_age": "Edad ng Pananim",

        "camera": "Camera",

        "connected": "Nakakonekta",

        "offline": "Hindi Nakakonekta",

        "healthy": "Malusog",

        "farm_health": "Kalusugan ng Bukid",

        "language": "Wika",

        "theme": "Tema"

    },

    "ceb": {},

    "ilo": {},

    "pam": {}

}

# ==========================================================
# SET LANGUAGE
# ==========================================================

def set_language(code):

    global CURRENT_LANGUAGE

    if code in TRANSLATIONS:

        CURRENT_LANGUAGE = code

# ==========================================================
# GET LANGUAGE
# ==========================================================

def get_language():

    return CURRENT_LANGUAGE

# ==========================================================
# TRANSLATE
# ==========================================================

def tr(key):

    language = TRANSLATIONS.get(

        CURRENT_LANGUAGE,

        TRANSLATIONS["en"]

    )

    if key in language:

        return language[key]

    return TRANSLATIONS["en"].get(

        key,

        key

    )

# ==========================================================
# AVAILABLE LANGUAGES
# ==========================================================

def available_languages():

    return list(

        SUPPORTED_LANGUAGES.keys()

    )

# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    print()

    print("Current Language")

    print(get_language())

    print()

    print(tr("capture"))

    print()

    set_language("fil")

    print(tr("capture"))

    print()

    print(available_languages())