import importlib
import sqlite3
import sys

PACKAGES = {
    "Streamlit": "streamlit",
    "NumPy": "numpy",
    "Pandas": "pandas",
    "Scikit-learn": "sklearn",
    "Sentence Transformers": "sentence_transformers",
    "NLTK": "nltk",
    "PyMuPDF": "pymupdf",
    "Python DOCX": "docx",
    "Faster Whisper": "faster_whisper",
    "SoundFile": "soundfile",
    "Plotly": "plotly",
    "Python Dotenv": "dotenv",
}

print("=" * 55)
print("       INTERVIEWIQ ENVIRONMENT VERIFICATION")
print("=" * 55)

print(f"\nPython version: {sys.version.split()[0]}")
print(f"Python executable: {sys.executable}")

passed = 0
failed = 0

print("\nChecking required packages:\n")

for name, module in PACKAGES.items():
    try:
        importlib.import_module(module)
        print(f"[PASS] {name}")
        passed += 1
    except Exception as error:
        print(f"[FAIL] {name}: {error}")
        failed += 1

try:
    connection = sqlite3.connect(":memory:")
    connection.execute("CREATE TABLE test (id INTEGER)")
    connection.close()
    print("[PASS] Built-in SQLite")
    passed += 1
except Exception as error:
    print(f"[FAIL] Built-in SQLite: {error}")
    failed += 1

print("\n" + "=" * 55)
print(f"Total passed: {passed}")
print(f"Total failed: {failed}")
print("=" * 55)

if failed == 0:
    print("\nInterviewIQ environment is ready!")
else:
    print("\nSome components need attention.")
