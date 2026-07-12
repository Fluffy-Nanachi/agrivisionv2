"""
==========================================================
AgriVision AI
Main Application
Version 2.0
==========================================================
"""

import traceback

from gui import AgriVisionApp

from predictor import verify_model

from utils import (

    create_project_folders,

    system_information

)


# ==========================================================
# STARTUP
# ==========================================================

def startup():

    print()

    print("==========================================")

    print("AgriVision AI")

    print("Rice Disease Detection System")

    print("Version 2.0")

    print("==========================================")

    print()

    # Create folders

    create_project_folders()

    print("Project folders checked.")

    # System information

    info = system_information()

    print()

    print("System Information")

    print("---------------------------")

    print(f"Operating System : {info['os']}")

    print(f"Release          : {info['release']}")

    print(f"Machine          : {info['machine']}")

    print(f"Processor        : {info['processor']}")

    print(f"Raspberry Pi     : {info['raspberry_pi']}")

    print()

    # Verify AI

    verify_model()

    print("Startup Complete.")

    print()


# ==========================================================
# MAIN
# ==========================================================

def main():

    try:

        startup()

        app = AgriVisionApp()

        app.mainloop()

    except KeyboardInterrupt:

        print()

        print("Application interrupted.")

    except Exception:

        print()

        print("==========================================")

        print("An unexpected error occurred.")

        print("==========================================")

        traceback.print_exc()

        print()

    finally:

        print()

        print("Closing AgriVision AI...")

        print("Goodbye.")

        print()


# ==========================================================
# ENTRY
# ==========================================================

if __name__ == "__main__":

    main()