import sys
import os

print(f"Python executable: {sys.executable}")
print(f"CWD: {os.getcwd()}")

try:
    print("Attempting to import torch...")
    import torch
    print(f"Torch version: {torch.__version__}")
    print("Torch imported successfully.")
except ImportError as e:
    print(f"Failed to import torch: {e}")
except OSError as e:
    print(f"OSError importing torch: {e}")
except Exception as e:
    print(f"Unexpected error importing torch: {e}")

try:
    print("Attempting to import docling...")
    from docling.document_converter import DocumentConverter
    print("Docling imported successfully.")
except ImportError as e:
    print(f"Failed to import docling: {e}")
except Exception as e:
    print(f"Unexpected error importing docling: {e}")
