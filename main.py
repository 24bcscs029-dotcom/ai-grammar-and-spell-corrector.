#!/usr/bin/env python3
"""
AI Corrector - Simple Grammar Correction Tool
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from ui.main_window import CorrectorApp


def main():
    app = CorrectorApp()
    app.mainloop()


if __name__ == "__main__":
    main()


if __name__ == "__main__":
    main()
