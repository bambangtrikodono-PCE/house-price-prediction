"""
Entry point for the House Price Prediction Application.
"""
import sys
import ctypes
from PyQt6.QtWidgets import QApplication
from src.house_price.app.gui import HousePriceApp
from src.house_price.app.styles import MAIN_STYLESHEET

def main():
    # Setup AppUserModelID for Taskbar Icon
    myappid = 'ular_kasur.house_price.ngamprah.v2'
    try:
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
    except ImportError:
        pass

    app = QApplication(sys.argv)
    
    # Apply Global Styles
    app.setStyleSheet(MAIN_STYLESHEET)
    
    window = HousePriceApp()
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
