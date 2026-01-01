"""
Module for the Location Picker Dialog using PyQt6-WebEngine.
"""
import os
from PyQt6.QtWidgets import QDialog, QVBoxLayout, QPushButton, QLabel, QMessageBox
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtCore import QUrl
from geopy.distance import geodesic

from PyQt6.QtWebEngineCore import QWebEngineSettings

# Padalarang Toll Gate Coordinates (Updated: User Preference)
TOLL_COORDS = (-6.852821695882149, 107.4999913157032)

class LocationPicker(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Select Project Location")
        self.resize(800, 600)
        self.selected_coords = None
        
        layout = QVBoxLayout()
        
        # Instructions
        layout.addWidget(QLabel("Click on the map to mark your project location."))
        
        # Web View
        self.webview = QWebEngineView()
        
        # Enable Local Access to Remote URLs (CRITICAL for Leaflet CDN)
        settings = self.webview.settings()
        settings.setAttribute(QWebEngineSettings.WebAttribute.LocalContentCanAccessRemoteUrls, True)
        settings.setAttribute(QWebEngineSettings.WebAttribute.LocalContentCanAccessFileUrls, True)
        settings.setAttribute(QWebEngineSettings.WebAttribute.JavascriptEnabled, True)
        
        # Load local HTML file
        curr_dir = os.getcwd()
        map_path = os.path.join(curr_dir, "assets", "map.html")
        self.webview.setUrl(QUrl.fromLocalFile(map_path))
        
        # Monitor title changes (Hack to get data from JS)
        self.webview.titleChanged.connect(self._on_title_changed)
        
        layout.addWidget(self.webview)
        
        # Buttons
        self.btn_confirm = QPushButton("Confirm This Location")
        self.btn_confirm.setEnabled(False)
        self.btn_confirm.clicked.connect(self.accept)
        self.btn_confirm.setStyleSheet("""
            background-color: #2563eb; color: white; padding: 10px; border-radius: 8px; font-weight: bold;
        """)
        
        layout.addWidget(self.btn_confirm)
        self.setLayout(layout)

    def _on_title_changed(self, title):
        """Receives coordinates from the JavaScript via document.title hack."""
        if title.startswith("COORD:"):
            try:
                coords_str = title.split(":")[1]
                lat, lng = map(float, coords_str.split(","))
                self.selected_coords = (lat, lng)
                self.btn_confirm.setEnabled(True)
                self.btn_confirm.setText(f"Confirm Location ({lat:.4f}, {lng:.4f})")
            except ValueError:
                pass

    def get_distance_to_toll(self):
        """Calculates distance from selected point to Padalarang Toll Gate in km."""
        if self.selected_coords:
            # Using Geopy for accurate geodesic distance
            dist = geodesic(self.selected_coords, TOLL_COORDS).km
            return round(dist, 2)
        return 0.0
