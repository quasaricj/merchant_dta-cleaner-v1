import subprocess
import sys
import os

def install_pyinstaller():
    """
    Checks if PyInstaller is installed and installs it if it's missing.
    """
    try:
        print(">>> Checking for PyInstaller...")
        import PyInstaller
        print(">>> PyInstaller is already installed.")
        return True
    except ImportError:
        print(">>> PyInstaller not found. Attempting to install...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pyinstaller"])
            print(">>> PyInstaller installed successfully.")
            return True
        except subprocess.CalledProcessError as e:
            print(f"Could not install PyInstaller. Error: {e}")
            return False

def create_executable():
    """
    Runs the PyInstaller command to build the standalone executable.
    """
    if not os.path.exists("src/main.py"):
        print("Error: Could not find the main entry point: src/main.py")
        return

    print("\n>>> Starting the build process. This may take several minutes...")

    # Define the command arguments for PyInstaller
    command = [
        sys.executable,
        "-m",
        "PyInstaller",
        "--onefile",
        "--windowed",
        "--add-data", "config/mapping_presets:config/mapping_presets",
        "--hidden-import", "openpyxl",
        "--hidden-import", "google.generativeai",
        "--hidden-import", "google.ai",
        "--hidden-import", "google.api",
        "--exclude-module", "PyQt5",
        "--distpath", "./dist",
        "--workpath", "./build",
        "src/main.py",
    ]

    try:
        # Run the command and print output in real-time
        process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8')

        while True:
            output = process.stdout.readline()
            if output == '' and process.poll() is not None:
                break
            if output:
                print(output.strip())

        return_code = process.poll()

        if return_code == 0:
            print("\n>>> Build Successful! The executable is in the 'dist' folder.")
        else:
            print(f"\n>>> Build Failed with return code: {return_code}")

    except Exception as e:
        print(f"An unexpected error occurred during the build. Error: {e}")

if __name__ == "__main__":
    print(">>> This script will package the application into a single executable file.")
    if install_pyinstaller():
        create_executable()
