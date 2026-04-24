#!/usr/bin/env python3
"""
Model setup script - Download and cache the T5 grammar correction model
Run this once before using the main application
"""

import sys
import os

# Add src folder to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from utils.grammar_correction import (
    download_model_for_language,
    check_if_model_downloaded,
    load_model_from_disk
)

def main():
    print("\n" + "="*60)
    print("AI Corrector - Model Setup")
    print("="*60)
    
    if check_if_model_downloaded("en_us"):
        print("\n✓ Model already downloaded!")
        print("Testing model load...")
        model, tokenizer = load_model_from_disk("en_us")
        
        if model and tokenizer:
            print("✓ Model loaded successfully!")
            return
    
    print("\nModel not found. Starting download...")
    print("This will download ~1.5GB and may take several minutes...\n")
    
    success = download_model_for_language("en_us")
    
    if success:
        print("\n✓ Model downloaded successfully!")
        print("Testing model load...")
        
        model, tokenizer = load_model_from_disk("en_us")
        
        if model and tokenizer:
            print("✓ Model loaded successfully!")
            print("\nYou can now run: python main.py")
            return
    
    print("\n✗ Error: Failed to download/load model")
    print("Please check your internet connection and try again")
    sys.exit(1)


if __name__ == "__main__":
    main()