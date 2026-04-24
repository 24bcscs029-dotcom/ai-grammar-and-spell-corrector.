# AI Grammar Corrector

A simple desktop application that uses AI to correct grammar and spelling in text.

## Features

- Real-time grammar correction using T5 model
- Clean, simple UI
- Automatic model download on first run

## Installation

1. Install Python 3.8 or later
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

**First run only** - Setup the model:
```bash
python setup_model.py
```

This downloads the T5 grammar correction model (~1.5GB). You only need to do this once.

Then run the application:
```bash
python main.py
```

1. Enter text in the input box
2. Click "Correct Grammar" button
3. View the corrected text in the output box

## How it works

- The app uses a T5 Transformer model trained for grammar correction
- Text is processed locally on your machine for privacy
- First correction may take a few seconds as the model processes the text

## Requirements

- Python 3.8+
- See requirements.txt for dependencies

