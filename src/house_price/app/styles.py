"""
QSS Stylesheets for the House Price Prediction Application.
"""

MAIN_STYLESHEET = """
    QWidget {
        background-color: #0b1220;
        color: #e5e7eb;
        font-family: 'Inter', 'Segoe UI', 'Arial';
        font-size: 14px;
    }

    QLabel#Title {
        font-size: 22px;
        font-weight: 700;
        color: #38bdf8;
    }

    QLabel#Subtitle {
        font-size: 13px;
        color: #94a3b8;
    }

    QLabel#SidebarTitle {
        font-size: 18px;
        font-weight: 700;
        color: #38bdf8;
    }

    QLabel#SidebarText {
        color: #cbd5f5;
        font-size: 12px;
    }

    QLineEdit {
        background-color: #020617;
        border: 1px solid #1e293b;
        border-radius: 12px;
        padding: 12px;
        color: #f8fafc;
    }

    QLineEdit:focus {
        border: 1px solid #38bdf8;
    }

    QPushButton {
        background-color: qlineargradient(
            x1:0, y1:0, x2:1, y2:0,
            stop:0 #2563eb,
            stop:1 #38bdf8
        );
        color: white;
        border-radius: 14px;
        padding: 14px;
        font-weight: bold;
        font-size: 15px;
    }

    QPushButton:hover {
        background-color: qlineargradient(
            x1:0, y1:0, x2:1, y2:0,
            stop:0 #1d4ed8,
            stop:1 #0ea5e9
        );
    }
    
    QPushButton:pressed {
        background-color: #1e40af;
    }

    QLabel#Card {
        background-color: #020617;
        border: 1px solid #1e293b;
        border-radius: 18px;
        padding: 16px;
    }
"""

SIDEBAR_CONTAINER_STYLE = """
    background-color: #020617;
    border-right: 1px solid #1e293b;
    padding: 16px;
"""

CONTENT_CONTAINER_STYLE = "padding: 20px;"
