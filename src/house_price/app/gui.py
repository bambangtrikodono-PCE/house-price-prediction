"""
Main GUI Module using PyQt6.
"""
import sys
import os
from PyQt6.QtWidgets import (
    QWidget, QLabel, QLineEdit, QPushButton, 
    QVBoxLayout, QFormLayout, QMessageBox, QHBoxLayout,
    QFileDialog, QDialog, QTabWidget, QGroupBox, QGridLayout,
    QTableWidget, QTableWidgetItem, QHeaderView
)
from PyQt6.QtGui import QIcon, QAction, QColor
from PyQt6.QtCore import Qt

from src.house_price.core.config import (
    MODEL_INTERCEPT, MODEL_COEF_LAND, MODEL_COEF_BUILDING, MODEL_COEF_DIST,
    BASE_LAND_PRICE, CONSTRUCTION_COST, LEGAL_COST
)
from src.house_price.app.styles import MAIN_STYLESHEET, SIDEBAR_CONTAINER_STYLE, CONTENT_CONTAINER_STYLE
from src.house_price.app.reports import PDFReportGenerator
from src.house_price.app.maps import LocationPicker
from src.house_price.app.charts import MarketScatterChart
from src.house_price.core.finance import calculate_mortgage
from src.house_price.core.database import ProjectDatabase

class HousePriceApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("House Price Calc - Developer Tool")
        self.setGeometry(300, 200, 700, 500) # Increased size for better layout

        # Set Icon (Handle path correctly)
        icon_path = os.path.join("assets", "icon.png")
        if os.path.exists(icon_path):
            self.setWindowIcon(QIcon(icon_path))

        self.db = ProjectDatabase()
        self.last_calculation_data = None
        self.init_ui()

    def init_ui(self):
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # --- Sidebar ---
        sidebar = QVBoxLayout()
        side_title = QLabel("🏡 House Price AI")
        side_title.setObjectName("SidebarTitle")
        
        side_desc = QLabel(
            "Decision-support tool for property developers.\n\n"
            "• Model: Linear Regression\n"
            "• Region: West Bandung\n"
            "• Mode: Offline\n"
        )
        side_desc.setObjectName("SidebarText")
        side_desc.setWordWrap(True)

        sidebar.addWidget(side_title)
        sidebar.addSpacing(10)
        sidebar.addWidget(side_desc)
        sidebar.addStretch()

        sidebar_container = QWidget()
        sidebar_container.setLayout(sidebar)
        sidebar_container.setFixedWidth(240)
        sidebar_container.setStyleSheet(SIDEBAR_CONTAINER_STYLE)

        # --- Main Content ---
        # --- Main Content (TABS) ---
        content_container = QWidget()
        content_layout = QVBoxLayout()
        
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet("""
            QTabWidget::pane { border: 0; }
            QTabBar::tab { background: #1e293b; color: #94a3b8; padding: 10px; margin-right: 5px; border-top-left-radius: 8px; border-top-right-radius: 8px; }
            QTabBar::tab:selected { background: #38bdf8; color: white; font-weight: bold; }
        """)

        # TAB 1: CALCULATOR
        self.tab_calc = QWidget()
        self.init_tab_calc()
        self.tabs.addTab(self.tab_calc, "Calculator")
        
        # TAB 2: ANALYTICS
        self.tab_analytics = QWidget()
        self.init_tab_analytics()
        self.tabs.addTab(self.tab_analytics, "Market Analytics")

        # TAB 3: HISTORY
        self.tab_history = QWidget()
        self.init_tab_history()
        self.tabs.addTab(self.tab_history, "History")

        content_layout.addWidget(self.tabs)
        content_container.setLayout(content_layout)
        content_container.setStyleSheet(CONTENT_CONTAINER_STYLE)

        main_layout.addWidget(sidebar_container)
        main_layout.addWidget(content_container)

        self.setLayout(main_layout)

    def init_tab_calc(self):
        """Initializes the Calculator Tab Layout."""
        layout = QVBoxLayout()
        
        title = QLabel("House Price Calculator")
        title.setObjectName("Title")
        subtitle = QLabel("Estimate selling price, cost (HPP), and profit (Ngamprah Area)")
        subtitle.setObjectName("Subtitle")

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addSpacing(15)

        # Form
        form = QFormLayout()
        form.setSpacing(10)

        self.luas_tanah = QLineEdit()
        self.luas_tanah.setPlaceholderText("Land Area (m²)")
        
        self.luas_bangunan = QLineEdit()
        self.luas_bangunan.setPlaceholderText("Building Area (m²)")
        
        # Jarak Tol with Map Button
        jarak_layout = QHBoxLayout()
        self.jarak_tol = QLineEdit()
        self.jarak_tol.setPlaceholderText("Distance to Toll (km)")
        
        self.btn_map = QPushButton("🗺️ Map")
        self.btn_map.setFixedWidth(60)
        self.btn_map.clicked.connect(self.open_map_picker)
        self.btn_map.setStyleSheet("background-color: #0ea5e9; padding: 5px;")
        
        jarak_layout.addWidget(self.jarak_tol)
        jarak_layout.addWidget(self.btn_map)
        
        form.addRow(QLabel("Land Area:"), self.luas_tanah)
        form.addRow(QLabel("Building Area:"), self.luas_bangunan)
        form.addRow(QLabel("Distance to Toll:"), jarak_layout)

        layout.addLayout(form)
        layout.addSpacing(15)

        # Buttons
        btn_layout = QHBoxLayout()
        self.btn_hitung = QPushButton("Calculate Estimate")
        self.btn_hitung.clicked.connect(self.calculate_price)
        
        self.btn_export = QPushButton("📄 Export PDF")
        self.btn_export.clicked.connect(self.export_pdf)
        self.btn_export.setEnabled(False) 
        self.btn_export.setStyleSheet("background-color: #10b981;") 

        self.btn_save = QPushButton("💾 Save")
        self.btn_save.clicked.connect(self.save_project)
        self.btn_save.setEnabled(False)
        self.btn_save.setStyleSheet("background-color: #6366f1;") # Indigo

        btn_layout.addWidget(self.btn_hitung)
        btn_layout.addWidget(self.btn_export)
        btn_layout.addWidget(self.btn_save)
        layout.addLayout(btn_layout)
        
        # Result Card
        self.hasil = QLabel("💡 Enter data to see estimation")
        self.hasil.setObjectName("Card")
        self.hasil.setWordWrap(True)
        layout.addWidget(self.hasil)
        
        # --- MORTGAGE SIMULATION (New) ---
        self.group_mortgage = QGroupBox("🏦 Mortgage Simulation (KPR)")
        self.group_mortgage.setStyleSheet("QGroupBox { font-weight: bold; border: 1px solid #334155; margin-top: 10px; padding: 10px; border-radius: 8px; } QGroupBox::title { subcontrol-origin: margin; left: 10px; padding: 0 5px; }")
        mortgage_layout = QGridLayout()
        
        self.input_dp = QLineEdit("20"); self.input_dp.setPlaceholderText("DP %")
        self.input_rate = QLineEdit("8.5"); self.input_rate.setPlaceholderText("Interest %")
        self.input_tenor = QLineEdit("15"); self.input_tenor.setPlaceholderText("Tenor (Years)")
        self.label_monthly = QLabel("Rp 0 / month")
        self.label_monthly.setStyleSheet("font-size: 16px; font-weight: bold; color: #fbbf24;") # Amber
        
        mortgage_layout.addWidget(QLabel("DP (%)"), 0, 0)
        mortgage_layout.addWidget(self.input_dp, 0, 1)
        mortgage_layout.addWidget(QLabel("Rate (%)"), 0, 2)
        mortgage_layout.addWidget(self.input_rate, 0, 3)
        mortgage_layout.addWidget(QLabel("Tenor (Y)"), 0, 4)
        mortgage_layout.addWidget(self.input_tenor, 0, 5)
        mortgage_layout.addWidget(QLabel("Est. Installment:"), 1, 0, 1, 2)
        mortgage_layout.addWidget(self.label_monthly, 1, 2, 1, 4)
        
        self.group_mortgage.setLayout(mortgage_layout)
        self.group_mortgage.setVisible(False) # Hidden until calculated
        layout.addWidget(self.group_mortgage)
        
        layout.addStretch()
        self.tab_calc.setLayout(layout)

    def init_tab_analytics(self):
        """Initializes the Analytics Tab."""
        layout = QVBoxLayout()
        self.chart = MarketScatterChart(self, width=5, height=4, dpi=100)
        layout.addWidget(self.chart)
        self.tab_analytics.setLayout(layout)

    def init_tab_history(self):
        """Initializes the History Tab."""
        layout = QVBoxLayout()
        
        # Refresh Button
        self.btn_refresh = QPushButton("🔄 Refresh History")
        self.btn_refresh.clicked.connect(self.load_history)
        self.btn_refresh.setFixedWidth(150)
        layout.addWidget(self.btn_refresh)
        
        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["Timestamp", "Land (m²)", "Building (m²)", "Dist (km)", "Price (M)"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setStyleSheet("QHeaderView::section { background-color: #1e293b; color: white; padding: 5px; } QTableWidget { gridline-color: #334155; }")
        
        layout.addWidget(self.table)
        self.tab_history.setLayout(layout)
        self.load_history() # Initial load

    def calculate_price(self):
        try:
            # 1. Input Validation
            lt_text = self.luas_tanah.text()
            lb_text = self.luas_bangunan.text()
            dist_text = self.jarak_tol.text()

            if not all([lt_text, lb_text, dist_text]):
                QMessageBox.warning(self, "Input Error", "Please fill in all fields!")
                return

            lt = float(lt_text)
            lb = float(lb_text)
            jarak = float(dist_text)

            # 2. Prediction (Linear Regression Formula)
            # y = intercept + w1*x1 + w2*x2 + w3*x3
            harga_prediksi = MODEL_INTERCEPT + (lt * MODEL_COEF_LAND) + (lb * MODEL_COEF_BUILDING) + (jarak * MODEL_COEF_DIST)
            
            # 3. Developer Cost Analysis
            # Assumptions imported from config
            est_tanah_permeter = max(BASE_LAND_PRICE - (jarak * 0.05), 1.5)
            est_tanah = lt * est_tanah_permeter
            est_bangun = lb * CONSTRUCTION_COST
            est_legal = LEGAL_COST
            
            est_hpp = est_tanah + est_bangun + est_legal
            est_profit = harga_prediksi - est_hpp
            
            profit_percent = (est_profit / est_hpp) * 100
            profit_color = "#22c55e" if est_profit > 0 else "#ef4444" # green-500 : red-500

            # 4. Result Display
            hasil_text = (
                f"<html>"
                f"<h3 style='color:#38bdf8'>🏠 Unit Type {int(lb)} / {int(lt)}</h3>"
                f"<hr style='background-color:#1e293b; height:1px; border:none;'>"
                f"<p style='font-size:18px; margin-bottom:10px;'>💰 <b>SELLING PRICE: Rp {harga_prediksi:,.1f} M</b></p>" 
                f"<table style='width:100%'>"
                f"<tr><td>• Land (Asset)</td><td align='right'>Rp {est_tanah:,.1f} M</td></tr>"
                f"<tr><td>• Building (Cost)</td><td align='right'>Rp {est_bangun:,.1f} M</td></tr>"
                f"<tr><td>• Legal & Ops</td><td align='right'>Rp {est_legal:,.1f} M</td></tr>"
                f"</table>"
                f"<hr style='background-color:#1e293b; height:1px; border:none;'>"
                f"<table style='width:100%; font-weight:bold'>"
                f"<tr><td>TOTAL COGS (HPP)</td><td align='right'>Rp {est_hpp:,.1f} M</td></tr>"
                f"<tr><td style='color:{profit_color}'>EST. PROFIT ({profit_percent:.1f}%)</td><td align='right' style='color:{profit_color}'>Rp {est_profit:,.1f} M</td></tr>"
                f"</table>"
                f"</html>"
            )
            self.hasil.setText(hasil_text)
            
            # Enable Export & Mortgage & Save
            self.btn_export.setEnabled(True)
            self.btn_save.setEnabled(True)
            self.group_mortgage.setVisible(True)
            self.update_mortgage(harga_prediksi * 1_000_000) # Convert Million to Full for calc
            
            # Update Chart
            self.chart.plot_market_position(harga_prediksi)
            
            self.last_calculation_data = {
                'land_area': lt,
                'building_area': lb,
                'dist_toll': jarak,
                'total_price': harga_prediksi,
                'breakdown': {
                    'land': est_tanah,
                    'building': est_bangun,
                    'legal': est_legal,
                    'hpp': est_hpp,
                    'profit': est_profit
                }
            }

        except ValueError:
            QMessageBox.warning(self, "Input Error", "Please enter valid numbers!")
        except Exception as e:
            QMessageBox.critical(self, "System Error", f"An error occurred: {str(e)}")

    def update_mortgage(self, price_full):
        """Updates the mortgage simulation result based on inputs."""
        try:
            dp = float(self.input_dp.text())
            rate = float(self.input_rate.text())
            tenor = int(self.input_tenor.text())
            
            res = calculate_mortgage(price_full, dp, rate, tenor)
            monthly = res['monthly_payment']
            
            self.label_monthly.setText(f"Rp {monthly:,.0f} / month")
        except ValueError:
            self.label_monthly.setText("Invalid Input")

    def save_project(self):
        """Saves current calculation to database."""
        if self.last_calculation_data:
            try:
                self.db.save_project(self.last_calculation_data)
                QMessageBox.information(self, "Success", "Project saved to database!")
                self.load_history() # Refresh table
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to save: {str(e)}")

    def load_history(self):
        """Loads data from DB to Table."""
        rows = self.db.get_history()
        self.table.setRowCount(len(rows))
        
        for i, row in enumerate(rows):
            # row: (id, timestamp, land, building, dist, price, json)
            self.table.setItem(i, 0, QTableWidgetItem(str(row[1])))
            self.table.setItem(i, 1, QTableWidgetItem(str(row[2])))
            self.table.setItem(i, 2, QTableWidgetItem(str(row[3])))
            self.table.setItem(i, 3, QTableWidgetItem(str(row[4])))
            self.table.setItem(i, 4, QTableWidgetItem(f"{row[5]:.1f}"))

    def open_map_picker(self):
        """Open the Map Dialog to pick location."""
        picker = LocationPicker(self)
        if picker.exec() == QDialog.DialogCode.Accepted:
            dist = picker.get_distance_to_toll()
            self.jarak_tol.setText(str(dist))
            QMessageBox.information(self, "Location Selected", 
                                    f"Distance to Padalarang Toll Gate: {dist} km")

    def export_pdf(self):
        """Export the last calculation to PDF."""
        if not hasattr(self, 'last_calculation_data'):
            return

        filename, _ = QFileDialog.getSaveFileName(self, "Save Report", 
                                                  "Project_Estimate.pdf", "PDF Files (*.pdf)")
        if filename:
            try:
                gen = PDFReportGenerator(filename)
                gen.generate_report(self.last_calculation_data)
                QMessageBox.information(self, "Success", f"Report saved at:\n{filename}")
            except Exception as e:
                QMessageBox.critical(self, "Failed", f"Failed to save PDF:\n{str(e)}")
