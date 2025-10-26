"""
Solar System Information Query System 
Author: Owajoba Oluwasegun Charles
Course: FUNDAMENTALS OF COMPUTING
Date: October 2025

Description:
This Python program displays information about planets in our solar system.
It allows users to query each planet’s name, mass, distance from the Sun, and moons.
Users can interact with the system through a simple console interface.

Key references used in this programme:
- Planetary data (mass, distance, moons) were referenced from Wikipedia:       https://en.wikipedia.org/wiki/Planet
  - Real Python, 2024. Inheritance in Python. [online video] Available at: https://realpython.com/videos/inheritance-python/
    - GeeksforGeeks, 2024. Python super(). [online] Available at: https://www.geeksforgeeks.org/python-super/
    - Python Software Foundation, 2024. unittest — Unit testing framework. [online] Available at: https://docs.python.org/3/library/unittest.html
    - Python Software Foundation, 2024. unittest.mock — mock object library. [online] Available at: https://docs.python.org/3/library/unittest.mock.html
    - Stack Overflow, 2024. Reading JSON from a file. [online] Available at: https://stackoverflow.com/questions/20199126/reading-json-from-a-file
    - W3Schools, 2024. Python JSON. [online] Available at: https://www.w3schools.com/python/python_json.asp
    - GeeksforGeeks, 2024. Read JSON file using Python. [online] Available at: https://www.geeksforgeeks.org/read-json-file-using-python/
    - Python Software Foundation, 2024. PEP 257 — Docstring Conventions. [online] Available at: https://peps.python.org/pep-0257/
    - Python Software Foundation, 2024. PEP 3107 — Function Annotations. [online] Available at: https://peps.python.org/pep-3107/
    - Stack Overflow, 2024. Where can I find proper examples of the PEP 257 docstring conventions?. [online] Available at: https://stackoverflow.com/questions/10017776/where-can-i-find-proper-examples-of-the-pep-257-docstring-conventions
    - Stack Overflow, 2024. What is the best way to structure a Tkinter application?. [online] Available at: https://stackoverflow.com/questions/17466561/what-is-the-best-way-to-structure-a-tkinter-application
    - Celestial ssystem by Stephen Bannister GITHUB : https://github.com/StephenBannister/celestial_system

Code References and Acknowledgements:
- Adapted dictionary data structure ideas from Stack Overflow discussion:
  https://stackoverflow.com/questions/19991372/creating-dictionary-using-the-data-of-planets
- Adapted ideas from Celestial ssystem by Stephen Bannister GITHUB : https://github.com/StephenBannister/celestial_system

- Guidance and structural assistance provided by OpenAI ChatGPT (GPT-5)
  for improving program modularity, input validation, and documentation.
- GitHub Copilot was used for minor code completions and syntax refinement.

AI Transparency Statement:
This project was developed by Owajoba Oluwasegun Charles with partial assistance from
AI tools including ChatGPT (GPT-5) and GitHub Copilot. These tools were used to enhance
code structure, readability, and error handling. All code was reviewed, tested, and verified
by the author to ensure correctness and originality in accordance with academic integrity guidelines.
"""

import sys
import os
import traceback
from pathlib import Path

# Add src directory to Python path to import our modules
src_path = Path(__file__).parent / 'src'
sys.path.insert(0, str(src_path))

try:
    from console_ui import ConsoleInterface
    from solar_system import SolarSystemDataError
except ImportError as e:
    print(f"❌ Error importing required modules: {e}")
    print("Please make sure all files are present and Python can access them.")
    sys.exit(1)


def check_python_version() -> bool:
    """Check if Python version is compatible."""
    if sys.version_info < (3, 7):
        print("❌ Error: Python 3.7 or higher is required.")
        print(f"Current version: {sys.version}")
        return False
    return True


def check_data_files() -> bool:
    """Check if required data files exist."""
    required_files = [
        Path(__file__).parent / 'data' / 'planets.json',
    ]
    
    missing_files = [str(f) for f in required_files if not f.exists()]
    
    if missing_files:
        print("❌ Error: Required data files are missing:")
        for file_path in missing_files:
            print(f"  - {file_path}")
        return False
    
    return True


def print_system_info():
    """Print system information for debugging."""
    print("🖥️  System Information:")
    print(f"   Python version: {sys.version}")
    print(f"   Platform: {sys.platform}")
    print(f"   Current directory: {os.getcwd()}")
    print(f"   Script location: {Path(__file__).parent}")
    print()


def main():
    """Main entry point with comprehensive error handling."""
    try:
        width = 100  # width for centering output

        print("=" * width)
        print("🚀 Welcome to Solar System Information Query System 💻".center(width))
        print("Developed by Charles Owajoba".center(width))
        print("=" * width)

        # System checks
        print("Performing system checks...".center(width))

        if not check_python_version():
            sys.exit(1)

        if not check_data_files():
            print("\n💡 Tip: Make sure you're running this script from the solar_system_explorer directory")
            print("and that the data/planets.json file exists.")
            sys.exit(1)

        print("✅ All system checks passed!".center(width))
        print("=" * width)

        # Continue to launch the console interface (as in original)
        interface = ConsoleInterface()
        interface.run()

    except KeyboardInterrupt:
        print("\n\n👋 Application interrupted by user. Goodbye!")

    except SolarSystemDataError as e:
        print(f"\n❌ Data Error: {e}")
        print("Please check your data files and try again.")
        sys.exit(1)

    except ImportError as e:
        print(f"\n❌ Import Error: {e}")
        print("Please make sure all required Python files are present.")
        print_system_info()
        sys.exit(1)

    except Exception as e:
        print(f"\n💥 Unexpected Error: {e}")
        print("\nFull error details:")
        traceback.print_exc()
        print("\nIf this error persists, please check your Python installation and file permissions.")
        sys.exit(1)


if __name__ == "__main__":
    main()