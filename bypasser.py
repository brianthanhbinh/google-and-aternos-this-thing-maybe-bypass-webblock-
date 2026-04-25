import sys
import os
import time

# --- PORTABLE PATH ---
current_dir = os.path.dirname(os.path.abspath(__file__))
lib_folder = os.path.join(current_dir, "lib")
if lib_folder not in sys.path:
    sys.path.insert(0, lib_folder)

import webview # Requires: pip install pywebview -t ./lib

def launch_stealth():
    print("Launched")
    
    # We target Aternos directly
    # 'ce' means Edge Chromium - the default on school PCs
    window = webview.create_window(
        'Aternos', 
        'https://aternos.org',
        width=1000,
        height=700,
        resizable=True,
        confirm_close=False
    )
    window = webview.create_window(
        'Google', 
        'https://google.com',
        width=1000,
        height=700,
        resizable=True,
        confirm_close=False
    )

    # This starts the real browser engine
    # NetSupport usually just sees 'Python.exe' or 'WebView2'
    webview.start(gui='edgechromium')

if __name__ == "__main__":
    launch_stealth()
