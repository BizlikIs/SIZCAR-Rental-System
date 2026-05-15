from __future__ import annotations

import calendar
import shutil
from datetime import date, datetime, timedelta
from pathlib import Path
import math
import random
from typing import Callable

from PyQt5.QtCore import QDate, QEasingCurve, QPropertyAnimation, QSize, Qt, QTime, QTimer, pyqtSignal
from PyQt5.QtGui import QColor, QFont, QIcon, QPainter, QPen, QPixmap, QPainterPath, QLinearGradient, QBrush, QRadialGradient
from PyQt5.QtWidgets import (
    QAbstractItemView,
    QApplication,
    QButtonGroup,
    QCheckBox,
    QComboBox,
    QDialog,
    QFormLayout,
    QFrame,
    QFileDialog,
    QGraphicsOpacityEffect,
    QGridLayout,
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QMenu,
    QMessageBox,
    QPushButton,
    QScrollArea,
    QSizePolicy,
    QSlider,
    QStackedWidget,
    QStyle,
    QTableWidget,
    QTableWidgetItem,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from veritabani import DatabaseManager


ACCENT = "#D4AF37"
ACCENT_HOVER = "#F3C94D"
BUTTON_GOLD = "#8C6A10"
BUTTON_GOLD_HOVER = "#7A5A00"
BUTTON_GOLD_PRESSED = "#5A4300"
BG_BASE = "#010101"
BG_SURFACE = "rgba(12, 12, 16, 180)"
BG_SURFACE_HOVER = "rgba(22, 22, 28, 200)"
BG_CARD = "rgba(6, 6, 8, 160)"
BORDER_DIM = "rgba(212, 175, 55, 25)"
BORDER_GLOW = "rgba(212, 175, 55, 85)"
TEXT_MUTED = "#A0A0AD"
SUCCESS = "#10B981"
DANGER = "#EF4444"
ADMIN_GREEN = "#D4AF37"
BOOKING_TIME_OPTIONS = [
    f"{hour:02d}:{minute:02d}"
    for hour in range(9, 21)
    for minute in (0, 30)
    if not (hour == 20 and minute == 30)
]


APP_QSS = f"""
* {{
    font-family: "Segoe UI", "Arial";
    color: #FFFFFF;
    font-size: 14px;
}}

/* --- ULTRA MINIMALIST LOGIN --- */
QFrame#EliteRightPanel {{
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #050505, stop:0.25 #000000, stop:1 #000000);
}}
QLineEdit#EliteInput, QComboBox#EliteInput {{
    background: transparent;
    border: none;
    border-bottom: 2px solid rgba(255, 255, 255, 20);
    color: #FFFFFF;
    font-size: 17px;
    font-weight: 500;
    padding: 14px 4px;
    border-radius: 0px;
}}
QLineEdit#EliteInput:focus, QComboBox#EliteInput:focus {{
    border-bottom: 2px solid {ACCENT};
}}
QPushButton#EliteBtn {{
    background: rgba(30, 30, 35, 200);
    border: 1px solid {BORDER_GLOW};
    color: {ACCENT};
    font-size: 15px;
    font-weight: 800;
    letter-spacing: 4px;
    padding: 18px;
    border-radius: 8px;
}}
QPushButton#EliteBtn:hover {{
    background: rgba(50, 50, 60, 240);
    border: 1px solid #FFFFFF;
    color: #FFFFFF;
}}
QPushButton#EliteTab {{
    background: rgba(20, 20, 25, 180);
    color: rgba(255,255,255,180);
    font-size: 16px;
    font-weight: 800;
    letter-spacing: 2px;
    padding: 10px;
    border: 1px solid rgba(255, 255, 255, 20);
    border-radius: 8px;
}}
QPushButton#EliteTab:hover {{
    background: rgba(40, 40, 50, 220);
    color: #FFFFFF;
    border: 1px solid {BORDER_DIM};
}}
QPushButton#EliteTab:checked {{
    background: rgba(212, 175, 55, 40);
    color: {ACCENT};
    border: 1px solid {ACCENT};
}}
QPushButton#EliteRoleBtn {{
    background: rgba(15, 15, 20, 180);
    border: 1px solid rgba(255, 255, 255, 30);
    color: rgba(255, 255, 255, 180);
    font-size: 11px;
    font-weight: 900;
    letter-spacing: 2px;
    padding: 14px;
    border-radius: 8px;
}}
QPushButton#EliteRoleBtn:hover {{
    background: rgba(40, 40, 50, 220);
    color: #FFFFFF;
    border: 1px solid rgba(255, 255, 255, 80);
}}
QPushButton#EliteRoleBtn:checked {{
    border: 1px solid {ACCENT};
    color: {ACCENT};
    background: rgba(212, 175, 55, 30);
}}
/* --------------------------------- */

QWidget#Root {{
    background-color: {BG_BASE};
}}
QMainWindow, QStackedWidget, QScrollArea {{
    background-color: transparent;
}}
QLabel {{
    color: #FFFFFF;
    background: transparent;
}}
QFrame#AppShell, QFrame#Glass, QFrame#Sidebar, QFrame#Workspace, QFrame#Card {{
    background: {BG_SURFACE};
    border: 1px solid {BORDER_DIM};
    border-radius: 24px;
}}
QFrame#Card {{
    background: {BG_CARD};
    border: 1px solid {BORDER_DIM};
    border-radius: 16px;
}}
QFrame#Card:hover {{
    background: {BG_SURFACE_HOVER};
    border: 1px solid {BORDER_GLOW};
}}
QFrame#Hero {{
    background: transparent;
    border: 1px solid {BORDER_GLOW};
    border-radius: 24px;
}}
QFrame#Topbar {{
    background: transparent;
    border-bottom: 1px solid {BORDER_DIM};
}}
QFrame#SearchBox {{
    background: rgba(0, 0, 0, 76);
    border: 1px solid {BORDER_DIM};
    border-radius: 12px;
}}
QFrame#SearchBox:focus-within {{
    border: 1px solid {BORDER_GLOW};
}}
QFrame#IconBox {{
    background: rgba(226, 185, 97, 25);
    border: 1px solid rgba(226, 185, 97, 51);
    border-radius: 10px;
}}
QFrame#UserMini {{
    background: rgba(0, 0, 0, 51);
    border: 1px solid {BORDER_DIM};
    border-radius: 16px;
}}
QFrame#BookingBar {{
    background: rgba(15, 15, 18, 217);
    border: 1px solid rgba(255, 255, 255, 26);
    border-radius: 38px;
}}
QFrame#BookingField {{
    background: transparent;
    border: none;
}}
QLabel#FieldLabel {{
    color: rgba(255, 255, 255, 105);
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1px;
}}
QPushButton#RoundSearch {{
    background: {BUTTON_GOLD};
    color: #FFFFFF;
    border: 2px solid #FFE885;
    border-radius: 29px;
    font-size: 26px;
    font-weight: 700;
    padding: 0;
}}
QPushButton#RoundSearch:hover {{
    background: {BUTTON_GOLD_HOVER};
    border: 2px solid #FFFFFF;
    color: #FFFFFF;
}}
QPushButton#RoundSearch:pressed {{
    background: {BUTTON_GOLD_PRESSED};
    color: #FFFFFF;
}}
QLabel#Brand {{
    font-size: 26px;
    font-weight: 800;
    letter-spacing: 2px;
}}
QLabel#Title {{
    font-size: 30px;
    font-weight: 800;
}}
QLabel#HeroTitle {{
    font-size: 64px;
    font-weight: 800;
}}
QLabel#HeroLabel {{
    color: {ACCENT};
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 3px;
}}
QLabel#HeroSubtitle {{
    color: rgba(255, 255, 255, 153);
    font-size: 16px;
    font-weight: 500;
}}
QLabel#SectionTitle {{
    font-size: 24px;
    font-weight: 750;
}}
QLabel#Muted, QLabel#SmallMuted {{
    color: {TEXT_MUTED};
}}
QLabel#SmallMuted {{
    font-size: 12px;
}}
QLineEdit, QTextEdit, QComboBox {{
    background: rgba(0, 0, 0, 82);
    border: 1px solid {BORDER_DIM};
    border-radius: 12px;
    padding: 10px 12px;
    selection-background-color: {ACCENT};
}}
QLineEdit:focus, QTextEdit:focus, QComboBox:focus {{
    border: 1px solid {BORDER_GLOW};
    background: rgba(0, 0, 0, 128);
}}
QFrame#BookingBar QComboBox, QFrame#BookingBar QPushButton#DateTimePicker {{
    background: transparent;
    border: none;
    padding: 0;
    font-size: 16px;
    font-weight: 650;
}}
QPushButton {{
    background-color: #1E1E23;
    border: 1px solid rgba(212, 175, 55, 80);
    color: #F0D060;
    border-radius: 12px;
    padding: 10px 16px;
    font-weight: 700;
    outline: none;
}}
QPushButton:focus {{
    outline: none;
}}
QPushButton:hover {{
    background-color: #2A2A32;
    border: 1px solid {ACCENT};
    color: #FFFFFF;
}}
QPushButton:pressed {{
    background: {BUTTON_GOLD_PRESSED};
    color: #FFFFFF;
}}
QPushButton#Primary {{
    background: {BUTTON_GOLD};
    color: #FFFFFF;
    border: 1px solid #FFE885;
    border-radius: 12px;
    font-weight: 800;
}}
QPushButton#Primary:hover {{
    background: {BUTTON_GOLD_HOVER};
    color: #FFFFFF;
    border: 1px solid #FFFFFF;
}}
QPushButton#Primary:pressed {{
    background: {BUTTON_GOLD_PRESSED};
    color: #FFFFFF;
}}
QPushButton#AdminPrimary {{
    background: {BUTTON_GOLD};
    color: #FFFFFF;
    border: 1px solid #FFE885;
    border-radius: 12px;
    font-weight: 800;
}}
QPushButton#AdminPrimary:hover {{
    background: {BUTTON_GOLD_HOVER};
    color: #FFFFFF;
    border: 1px solid #FFFFFF;
}}
QPushButton#AdminPrimary:pressed {{
    background: {BUTTON_GOLD_PRESSED};
    color: #FFFFFF;
}}
QPushButton#Danger {{
    background: rgba(239, 68, 68, 100);
    color: #FFCDD2;
    border: 1px solid rgba(239, 68, 68, 200);
    border-radius: 12px;
}}
QPushButton#Danger:hover {{
    background: rgba(239, 68, 68, 200);
    color: #FFFFFF;
    border: 1px solid #FFFFFF;
}}
QPushButton#Danger:pressed {{
    background: #B91C1C;
    color: #FFFFFF;
}}
QPushButton#Outline {{
    background: rgba(15, 15, 20, 150);
    border: 1px solid {BORDER_DIM};
    color: #FFFFFF;
}}
QPushButton#Outline:hover {{
    background: rgba(30, 30, 35, 200);
    border: 1px solid {BORDER_GLOW};
}}
QPushButton#PremiumCard {{
    background: rgba(20, 20, 25, 180);
    border: 1px solid {BORDER_DIM};
    border-radius: 16px;
    text-align: left;
}}
QPushButton#PremiumCard:hover {{
    background: rgba(30, 30, 35, 220);
    border: 1px solid {BORDER_GLOW};
}}
QPushButton#PremiumCard:checked {{
    background: rgba(226, 185, 97, 12);
    border: 1px solid {ACCENT};
}}
QPushButton#Nav {{
    text-align: left;
    padding: 14px 16px;
    border-radius: 14px;
    color: {TEXT_MUTED};
    background: rgba(20, 20, 25, 150);
    border: 1px solid transparent;
    font-size: 16px;
}}
QPushButton#Nav:hover {{
    color: #FFFFFF;
    background: rgba(40, 40, 50, 200);
    border: 1px solid {BORDER_DIM};
}}
QPushButton#Nav:checked {{
    color: {ACCENT};
    background: rgba(212, 175, 55, 30);
    border: 1px solid {ACCENT};
    border-left: 4px solid {ACCENT};
}}
QPushButton#AdminNav:checked {{
    color: {ADMIN_GREEN};
    background: rgba(212, 175, 55, 30);
    border: 1px solid {ADMIN_GREEN};
    border-left: 4px solid {ADMIN_GREEN};
}}
QPushButton#AdminNav {{
    text-align: left;
    padding: 14px 16px;
    border-radius: 14px;
    color: {TEXT_MUTED};
    background: rgba(20, 20, 25, 150);
    border: 1px solid transparent;
    font-size: 16px;
}}
QPushButton#AdminNav:hover {{
    color: #FFFFFF;
    background: rgba(40, 40, 50, 200);
    border: 1px solid {BORDER_DIM};
}}
QPushButton#AdminGreen {{
    background: {BUTTON_GOLD};
    color: #FFFFFF;
    border-radius: 14px;
    padding: 12px 18px;
    font-weight: 900;
}}
QPushButton#AdminAddCar {{
    background: {BUTTON_GOLD};
    color: #FFFFFF;
    border: 1px solid rgba(255, 255, 255, 35);
    border-radius: 14px;
    padding: 0 22px;
    font-size: 15px;
    font-weight: 900;
}}
QPushButton#AdminAddCar:hover {{
    background: {BUTTON_GOLD_HOVER};
    color: #FFFFFF;
}}
QPushButton#AdminAddCar:disabled {{
    background: {BUTTON_GOLD};
    color: #FFFFFF;
    border: 1px solid rgba(255, 255, 255, 35);
}}
QPushButton#AdminBlue {{
    background: #1565C0;
    color: #FFFFFF;
    border-radius: 12px;
    font-weight: 850;
}}
QPushButton#AdminGhost {{
    background: rgba(30, 30, 35, 180);
    border: 1px solid rgba(255, 255, 255, 40);
    color: #FFFFFF;
}}
QPushButton#AdminGhost:hover {{
    background: rgba(50, 50, 60, 220);
    border: 1px solid {BORDER_GLOW};
}}
QPushButton#AdminEditAction {{
    background: rgba(33, 150, 243, 28);
    color: #8FD0FF;
    border: 1px solid rgba(33, 150, 243, 95);
    border-radius: 10px;
    padding: 8px 13px;
    font-size: 12px;
    font-weight: 900;
}}
QPushButton#AdminEditAction:hover {{
    background: rgba(33, 150, 243, 55);
}}
QPushButton#AdminDeleteAction {{
    background: rgba(239, 68, 68, 24);
    color: #FF9A9A;
    border: 1px solid rgba(239, 68, 68, 105);
    border-radius: 10px;
    padding: 8px 13px;
    font-size: 12px;
    font-weight: 900;
}}
QPushButton#AdminDeleteAction:hover {{
    background: rgba(239, 68, 68, 55);
}}
QPushButton#AdminCampaignDelete {{
    background: rgba(239, 68, 68, 18);
    color: #FFB4B4;
    border: 1px solid rgba(239, 68, 68, 70);
    border-radius: 10px;
    padding: 0 14px;
    font-size: 13px;
    font-weight: 900;
}}
QPushButton#AdminCampaignDelete:hover {{
    background: rgba(239, 68, 68, 42);
    color: #FFFFFF;
    border: 1px solid rgba(239, 68, 68, 130);
}}
QPushButton#AdminSaveRole {{
    background: {BUTTON_GOLD};
    color: #FFFFFF;
    border: 1px solid rgba(255, 255, 255, 38);
    border-radius: 0px;
    padding: 0 14px;
    font-size: 13px;
    font-weight: 850;
}}
QPushButton#AdminSaveRole:hover {{
    background: {BUTTON_GOLD_HOVER};
    color: #FFFFFF;
}}
QPushButton#AdminSaveRole:disabled {{
    background: rgba(255, 255, 255, 38);
    color: #FFFFFF;
}}
QPushButton#AdminUserAction {{
    background: rgba(30, 30, 35, 180);
    color: {TEXT_MUTED};
    border: 1px solid rgba(255, 255, 255, 20);
    border-radius: 8px;
    padding: 0;
    font-size: 20px;
    font-weight: 900;
}}
QPushButton#AdminUserAction:hover {{
    background: rgba(50, 50, 60, 220);
    color: #FFFFFF;
    border: 1px solid {BORDER_DIM};
}}
QPushButton#AdminUserAction:disabled {{
    color: rgba(255, 255, 255, 150);
    background: rgba(20, 20, 25, 100);
}}
QComboBox#AdminRoleCombo {{
    background: rgba(0, 0, 0, 55);
    border: 1px solid rgba(255, 255, 255, 75);
    border-radius: 0px;
    color: #FFFFFF;
    padding: 6px 10px;
    font-size: 13px;
    font-weight: 800;
}}
QComboBox#AdminRoleCombo:disabled {{
    color: rgba(255, 255, 255, 105);
    border: 1px solid rgba(255, 255, 255, 28);
}}
QFrame#AdminDateBox {{
    background: rgba(0, 0, 0, 72);
    border: 1px solid rgba(255, 255, 255, 22);
    border-radius: 14px;
}}
QFrame#AdminDateBox:hover {{
    border: 1px solid rgba(226, 185, 97, 75);
}}
QLabel#AdminDateLabel {{
    color: {TEXT_MUTED};
    font-size: 11px;
    font-weight: 900;
    letter-spacing: 1px;
}}
QPushButton#AdminCampaignDate {{
    background: rgba(20, 20, 25, 150);
    border: 1px solid transparent;
    color: #FFFFFF;
    padding: 6px 10px;
    border-radius: 8px;
    text-align: left;
    font-size: 17px;
    font-weight: 900;
}}
QPushButton#AdminCampaignDate:hover {{
    color: {ACCENT};
    background: rgba(40, 40, 50, 200);
    border: 1px solid {BORDER_DIM};
}}
QPushButton#AdminIcon {{
    background: rgba(255, 255, 255, 10);
    border: 1px solid rgba(255, 255, 255, 18);
    border-radius: 12px;
    font-size: 18px;
    padding: 8px;
}}
QToolTip {{
    background-color: #111217;
    color: #FFFFFF;
    border: 1px solid rgba(255, 255, 255, 45);
    border-radius: 8px;
    padding: 6px 10px;
}}
QFrame#AdminSidebar {{
    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #1A1A24, stop:1 #0F0F14);
    border: 1px solid rgba(255, 255, 255, 18);
    border-radius: 24px;
}}
QFrame#AdminWorkspace {{
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #0B0B0E, stop:0.55 #0A0A0D, stop:1 #060608);
    border: 1px solid rgba(255, 255, 255, 18);
    border-radius: 24px;
}}
QFrame#AdminPanel, QFrame#AdminKpi, QFrame#AdminTable, QFrame#AdminModal {{
    background: rgba(255, 255, 255, 6);
    border: 1px solid rgba(255, 255, 255, 18);
    border-radius: 18px;
}}
QFrame#AdminCampaignCard {{
    background: rgba(255, 255, 255, 5);
    border: 1px solid rgba(255, 255, 255, 14);
    border-radius: 14px;
}}
QFrame#AdminCampaignCard:hover {{
    background: rgba(255, 255, 255, 8);
    border: 1px solid rgba(212, 175, 55, 55);
}}
QFrame#AdminCampaignAccent {{
    background: rgba(212, 175, 55, 190);
    border: none;
    border-radius: 2px;
    min-width: 4px;
    max-width: 4px;
}}
QLabel#AdminCampaignTitle {{
    color: #FFFFFF;
    font-size: 15px;
    font-weight: 900;
}}
QLabel#AdminCampaignDesc {{
    color: rgba(255, 255, 255, 155);
    font-size: 12px;
    font-weight: 650;
}}
QLabel#AdminCampaignMeta {{
    color: {TEXT_MUTED};
    font-size: 12px;
    font-weight: 800;
}}
QLabel#AdminCampaignTag {{
    color: {ACCENT};
    background: rgba(226, 185, 97, 18);
    border: 1px solid rgba(226, 185, 97, 58);
    border-radius: 9px;
    padding: 4px 8px;
    font-size: 11px;
    font-weight: 900;
}}
QFrame#AdminKpi {{
    border-radius: 20px;
}}
QFrame#AdminKpiBar {{
    border: none;
    border-radius: 0px;
    min-height: 4px;
    max-height: 4px;
}}
QFrame#AdminTableHeader {{
    background: rgba(255, 255, 255, 12);
    border-top-left-radius: 16px;
    border-top-right-radius: 16px;
    min-height: 54px;
    max-height: 54px;
}}
QFrame#AdminTableRow {{
    background: rgba(255, 255, 255, 1);
    border-bottom: 1px solid rgba(255, 255, 255, 8);
    min-height: 76px;
    max-height: 76px;
}}
QFrame#AdminFleetHeader {{
    background: transparent;
    border: none;
}}
QFrame#AdminFleetRow {{
    background: rgba(255, 255, 255, 2);
    border-bottom: 1px solid rgba(255, 255, 255, 8);
}}
QLabel#AdminFleetTitle {{
    font-size: 24px;
    font-weight: 900;
}}
QLabel#AdminTableHeadText {{
    color: {TEXT_MUTED};
    font-size: 13px;
    font-weight: 900;
    letter-spacing: 1px;
}}
QLabel#AdminFleetModel {{
    font-size: 17px;
    font-weight: 900;
}}
QLabel#AdminMuted {{
    color: {TEXT_MUTED};
    font-size: 13px;
}}
QLabel#AdminHeading {{
    font-size: 27px;
    font-weight: 900;
}}
QLabel#AdminSubheading {{
    font-size: 24px;
    font-weight: 900;
}}
QLabel#AdminMetric {{
    font-size: 34px;
    font-weight: 950;
}}
QLabel#AdminKpiTitle {{
    color: {TEXT_MUTED};
    font-size: 17px;
    font-weight: 900;
}}
QLabel#AdminKpiIcon {{
    font-size: 27px;
    font-weight: 950;
}}
QFrame#AdminIconCircle {{
    border: none;
    border-radius: 34px;
}}
QFrame#AdminOperationRow {{
    background: transparent;
    border-bottom: 1px solid rgba(255, 255, 255, 10);
}}
QFrame#AdminOperationIcon {{
    border: none;
    border-radius: 24px;
}}
QLabel#AdminBadge {{
    border-radius: 10px;
    padding: 3px 8px;
    font-size: 12px;
    font-weight: 900;
    min-width: 42px;
}}
QCheckBox {{
    spacing: 8px;
}}
QCheckBox::indicator {{
    width: 18px;
    height: 18px;
    border-radius: 5px;
    border: 1px solid rgba(255, 255, 255, 45);
    background: rgba(0, 0, 0, 80);
}}
QCheckBox::indicator:checked {{
    background: {ADMIN_GREEN};
    border: 1px solid {ADMIN_GREEN};
}}
QPushButton#Chip {{
    border-radius: 18px;
    padding: 7px 12px;
    color: {TEXT_MUTED};
    border: 1px solid {BORDER_DIM};
    background: rgba(20, 20, 25, 160);
}}
QPushButton#Chip:hover {{
    background: rgba(40, 40, 50, 200);
    color: #FFFFFF;
}}
QPushButton#Chip:checked {{
    background: {BUTTON_GOLD};
    color: #FFFFFF;
    border: 1px solid {ACCENT};
}}
QTableWidget {{
    background: rgba(0, 0, 0, 41);
    border: 1px solid {BORDER_DIM};
    border-radius: 16px;
    gridline-color: {BORDER_DIM};
}}
QTableWidget::item {{
    padding: 8px;
}}
QHeaderView::section {{
    background: rgba(255, 255, 255, 13);
    color: {TEXT_MUTED};
    border: none;
    padding: 12px;
    font-size: 12px;
    font-weight: 700;
}}
QScrollArea {{
    background: transparent;
    border: none;
}}
QScrollBar:vertical {{
    background: transparent;
    width: 8px;
}}
QScrollBar::handle:vertical {{
    background: rgba(255, 255, 255, 46);
    border-radius: 4px;
}}
QMenu {{
    background: #111116;
    border: 1px solid {BORDER_DIM};
    border-radius: 12px;
    padding: 8px;
}}
QMenu::item {{
    padding: 9px 16px;
}}
QMenu::item:selected {{
    background: rgba(226, 185, 97, 41);
}}
QFrame#HomeFleetCard {{
    background: {BG_CARD};
    border: 1px solid rgba(255, 255, 255, 8);
    border-radius: 16px;
}}
QFrame#CardImage {{
    background: #0A0A0C;
    border: none;
    border-radius: 16px;
}}
QLabel#HomeCardName {{
    font-size: 18px;
    font-weight: 800;
}}
QLabel#HomeCardPrice {{
    font-size: 15px;
    font-weight: 800;
}}
QLabel#SpecsText {{
    color: rgba(255, 255, 255, 102);
    font-size: 12px;
}}
QPushButton#ProLink {{
    background: transparent;
    color: {ACCENT};
    padding: 0;
    font-size: 13px;
    font-weight: 800;
}}
QFrame#FleetFilter {{
    background: rgba(10, 10, 14, 200);
    border: 1px solid {BORDER_DIM};
    border-radius: 20px;
}}
QFrame#FleetCard {{
    background: rgba(8, 8, 12, 180);
    border: 1px solid {BORDER_DIM};
    border-radius: 20px;
}}
QFrame#FleetCard:hover {{
    background: rgba(20, 20, 28, 210);
    border: 1px solid {BORDER_GLOW};
}}
QFrame#FleetImage {{
    background: transparent;
    border-top-left-radius: 20px;
    border-top-right-radius: 20px;
}}
QLabel#BadgePill {{
    background: rgba(0, 0, 0, 150);
    border: 1px solid rgba(255, 255, 255, 28);
    border-radius: 10px;
    color: #FFFFFF;
    padding: 4px 8px;
    font-size: 12px;
    font-weight: 800;
}}
QPushButton#HeartButton {{
    background: rgba(0, 0, 0, 130);
    border: 1px solid rgba(226, 185, 97, 70);
    border-radius: 10px;
    color: {ACCENT};
    padding: 0;
}}
QLabel#BrandText {{
    color: {TEXT_MUTED};
    font-size: 10px;
    letter-spacing: 1px;
}}
QLabel#FleetCarName {{
    font-size: 23px;
    font-weight: 900;
}}
QFrame#SpecBox {{
    background: transparent;
    border: none;
}}
QLabel#SpecIcon {{
    color: #FFFFFF;
    font-size: 18px;
    font-weight: 700;
}}
QLabel#SpecValue {{
    color: {TEXT_MUTED};
    font-size: 12px;
}}
QLabel#FleetPrice {{
    font-size: 24px;
    font-weight: 900;
}}
QPushButton#RentMini {{
    background: {BUTTON_GOLD};
    color: #FFFFFF;
    border: 1px solid #FFE885;
    border-radius: 10px;
    padding: 10px 20px;
    font-size: 14px;
    font-weight: 800;
}}
QPushButton#RentMini:hover {{
    background: {BUTTON_GOLD_HOVER};
    color: #FFFFFF;
    border: 1px solid #FFFFFF;
}}
QPushButton#RentMini:pressed {{
    background: {BUTTON_GOLD_PRESSED};
    color: #FFFFFF;
}}
QPushButton#ApplyFilter {{
    background: {BUTTON_GOLD};
    color: #FFFFFF;
    border: 1px solid #FFE885;
    border-radius: 13px;
    padding: 14px 20px;
    font-size: 15px;
    font-weight: 800;
}}
QPushButton#ApplyFilter:hover {{
    background: {BUTTON_GOLD_HOVER};
    color: #FFFFFF;
    border: 1px solid #FFFFFF;
}}
QPushButton#ApplyFilter:pressed {{
    background: {BUTTON_GOLD_PRESSED};
    color: #FFFFFF;
}}
QFrame#ProfileSidebar, QFrame#ProfileContent {{
    background: rgba(255, 255, 255, 5);
    border: 1px solid rgba(255, 255, 255, 15);
    border-radius: 20px;
}}
QWidget#ProfilePage, QWidget#ProfileTabPage, QStackedWidget#ProfileStack {{
    background: transparent;
    border: none;
}}
QPushButton#AvatarEdit {{
    background: {BUTTON_GOLD};
    color: #FFFFFF;
    border: 1px solid rgba(255, 255, 255, 85);
    border-radius: 19px;
    padding: 0 14px;
    font-size: 12px;
    font-weight: 900;
}}
QPushButton#AvatarEdit:hover {{
    background: {BUTTON_GOLD};
    color: #FFFFFF;
    border: 1px solid rgba(255, 255, 255, 150);
}}
QPushButton#AvatarEdit:pressed {{
    background: {BUTTON_GOLD_PRESSED};
    color: #FFFFFF;
}}
QLabel#ProfileName {{
    font-size: 24px;
    font-weight: 900;
}}
QLabel#ProfileMember {{
    color: {ACCENT};
    font-size: 15px;
    font-weight: 800;
}}
QLabel#ProfileStatValue {{
    font-size: 23px;
    font-weight: 900;
}}
QLabel#ProfileStatLabel {{
    color: {TEXT_MUTED};
    font-size: 12px;
}}
QPushButton#ProfileNav {{
    background: rgba(20, 20, 25, 150);
    color: {TEXT_MUTED};
    border: 1px solid transparent;
    border-radius: 12px;
    text-align: left;
    padding: 12px 18px;
    font-size: 15px;
    font-weight: 700;
}}
QPushButton#ProfileNav:hover {{
    background: rgba(40, 40, 50, 200);
    color: #FFFFFF;
    border: 1px solid {BORDER_DIM};
}}
QPushButton#ProfileNav:checked {{
    background: rgba(212, 175, 55, 30);
    color: {ACCENT};
    border: 1px solid {ACCENT};
}}
QLabel#ProfileFieldLabel {{
    color: {TEXT_MUTED};
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 1px;
}}
QFrame#ProfileInput {{
    background: rgba(0, 0, 0, 58);
    border: 1px solid rgba(255, 255, 255, 13);
    border-radius: 12px;
}}
QFrame#ProfileInput:focus-within {{
    border: 1px solid rgba(255, 255, 255, 38);
    background: rgba(0, 0, 0, 100);
}}
QLabel#ProfileInputIcon {{
    color: {ACCENT};
    font-size: 23px;
    font-weight: 900;
}}
QLineEdit#ProfileLineEdit {{
    background: transparent;
    border: none;
    padding: 0;
    font-size: 17px;
    font-weight: 650;
}}
QPushButton#ProfileSave {{
    background: {BUTTON_GOLD};
    color: #FFFFFF;
    border: 1px solid rgba(255, 255, 255, 45);
    border-radius: 12px;
    padding: 14px 28px;
    font-size: 15px;
    font-weight: 900;
}}
QPushButton#ProfileSave:hover {{
    background: {BUTTON_GOLD_HOVER};
    color: #FFFFFF;
    border: 1px solid rgba(255, 255, 255, 70);
}}
QPushButton#ProfileSave:pressed {{
    background: {BUTTON_GOLD_PRESSED};
    color: #FFFFFF;
}}
QPushButton#ProfileSave:disabled {{
    background: rgba(16, 185, 129, 64);
    color: #D7FFF0;
    border: 1px solid rgba(16, 185, 129, 150);
}}
QFrame#PaymentCard {{
    background: rgba(255, 255, 255, 5);
    border: 1px solid rgba(255, 255, 255, 15);
    border-radius: 12px;
}}
QFrame#PaymentCardActive {{
    background: rgba(226, 185, 97, 13);
    border: 1px solid rgba(226, 185, 97, 80);
    border-radius: 12px;
}}
QLabel#CardBrand {{
    font-size: 20px;
    font-weight: 900;
}}
QLabel#CardNumber {{
    font-family: "Consolas";
    font-size: 17px;
    font-weight: 800;
    letter-spacing: 2px;
}}
QLabel#CardExpiry {{
    color: {TEXT_MUTED};
    font-size: 15px;
}}
QFrame#DocCard {{
    background: rgba(255, 255, 255, 5);
    border: 1px solid rgba(255, 255, 255, 15);
    border-radius: 12px;
}}
QLabel#DocIconSuccess {{
    background: {SUCCESS};
    color: #050505;
    border-radius: 12px;
    font-size: 16px;
    font-weight: 900;
}}
QLabel#DocIconPending {{
    background: #FFFFFF;
    color: #050505;
    border-radius: 12px;
    font-size: 16px;
    font-weight: 900;
}}
QFrame#SupportPanel, QFrame#SupportChat {{
    background: rgba(255, 255, 255, 5);
    border: 1px solid rgba(255, 255, 255, 15);
    border-radius: 20px;
}}
QFrame#SupportHero {{
    background: rgba(0, 0, 0, 42);
    border: 1px solid rgba(255, 255, 255, 13);
    border-radius: 18px;
}}
QLabel#SupportEyebrow {{
    color: {ACCENT};
    font-size: 11px;
    font-weight: 900;
    letter-spacing: 2px;
}}
QLabel#SupportTitle {{
    font-size: 30px;
    font-weight: 900;
}}
QLabel#SupportText {{
    color: rgba(255, 255, 255, 150);
    font-size: 15px;
}}
QFrame#SupportCard {{
    background: rgba(0, 0, 0, 44);
    border: 1px solid rgba(255, 255, 255, 13);
    border-radius: 16px;
}}
QLabel#SupportCardIcon {{
    color: {ACCENT};
    font-size: 27px;
    font-weight: 900;
}}
QLabel#SupportCardTitle {{
    font-size: 16px;
    font-weight: 900;
}}
QLabel#SupportCardText {{
    color: {TEXT_MUTED};
    font-size: 12px;
}}
QFrame#ChatHeader {{
    background: rgba(0, 0, 0, 55);
    border-bottom: 1px solid rgba(255, 255, 255, 13);
    border-top-left-radius: 20px;
    border-top-right-radius: 20px;
}}
QLabel#AgentAvatar {{
    background: #FFFFFF;
    color: #050505;
    border-radius: 24px;
    font-size: 22px;
    font-weight: 900;
}}
QLabel#AgentTitle {{
    font-size: 19px;
    font-weight: 900;
}}
QLabel#AgentStatus {{
    color: {TEXT_MUTED};
    font-size: 12px;
}}
QFrame#MessageReceived {{
    background: rgba(255, 255, 255, 13);
    border-radius: 16px;
    border-bottom-left-radius: 4px;
}}
QFrame#MessageSent {{
    background: {ACCENT};
    border-radius: 16px;
    border-bottom-right-radius: 4px;
}}
QLabel#MessageReceivedText {{
    color: #FFFFFF;
    font-size: 14px;
    line-height: 1.5;
}}
QLabel#MessageSentText {{
    color: #050505;
    font-size: 14px;
    line-height: 1.5;
}}
QLabel#MessageTime {{
    color: rgba(255, 255, 255, 110);
    font-size: 10px;
}}
QLabel#MessageSentTime {{
    color: rgba(0, 0, 0, 120);
    font-size: 10px;
}}
QFrame#ChatFooter {{
    background: rgba(0, 0, 0, 35);
    border-top: 1px solid rgba(255, 255, 255, 13);
    border-bottom-left-radius: 20px;
    border-bottom-right-radius: 20px;
}}
QLineEdit#ChatInput {{
    background: rgba(0, 0, 0, 90);
    border: 1px solid rgba(255, 255, 255, 13);
    border-radius: 21px;
    padding: 10px 16px;
    font-size: 14px;
}}
QPushButton#AttachButton {{
    background: transparent;
    color: {TEXT_MUTED};
    padding: 0;
    font-size: 22px;
}}
QPushButton#SendButton {{
    background: transparent;
    color: {ACCENT};
    padding: 0;
    font-size: 26px;
    font-weight: 900;
}}
QFrame#CampaignHero {{
    background: #08080A;
    border: 1px solid rgba(255, 255, 255, 13);
    border-radius: 24px;
}}
QFrame#CampaignCard {{
    background: #1B1B1D;
    border: 1px solid rgba(255, 255, 255, 13);
    border-radius: 22px;
}}
QFrame#CampaignGoldCard {{
    background: #2A2105;
    border: 1px solid rgba(226, 185, 97, 28);
    border-radius: 22px;
}}
QLabel#CampaignTag {{
    color: {ACCENT};
    background: rgba(226, 185, 97, 22);
    border: 1px solid rgba(226, 185, 97, 180);
    padding: 4px 8px;
    font-size: 15px;
    font-weight: 800;
}}
QLabel#CampaignHeroTitle {{
    font-size: 36px;
    font-weight: 900;
}}
QLabel#CampaignCardTitle {{
    font-size: 23px;
    font-weight: 900;
}}
QLabel#CampaignDesc {{
    color: rgba(255, 255, 255, 170);
    font-size: 16px;
}}
QLabel#CampaignSmallDesc {{
    color: {TEXT_MUTED};
    font-size: 15px;
}}
QFrame#CountdownBox {{
    background: rgba(0, 0, 0, 86);
    border: 1px solid rgba(255, 255, 255, 15);
    border-radius: 12px;
}}
QLabel#CountdownNumber {{
    font-size: 26px;
    font-weight: 900;
}}
QLabel#CountdownLabel {{
    color: {TEXT_MUTED};
    font-size: 10px;
}}
QLabel#CampaignIcon {{
    background: rgba(255, 255, 255, 18);
    color: #FFFFFF;
    border-radius: 28px;
    font-size: 26px;
    font-weight: 900;
}}
QLabel#CampaignGoldIcon {{
    background: rgba(226, 185, 97, 32);
    color: {ACCENT};
    border-radius: 28px;
    font-size: 26px;
    font-weight: 900;
}}
QPushButton#CampaignWhite {{
    background: {BUTTON_GOLD};
    color: #FFFFFF;
    border: 1px solid #FFE885;
    border-radius: 12px;
    padding: 14px 28px;
    font-size: 15px;
    font-weight: 900;
}}
QPushButton#CampaignWhite:hover {{
    background: {BUTTON_GOLD_HOVER};
    color: #FFFFFF;
    border: 1px solid #FFFFFF;
}}
QPushButton#CampaignWhite:pressed {{
    background: {BUTTON_GOLD_PRESSED};
    color: #FFFFFF;
}}
QPushButton#CampaignOutline {{
    background: rgba(30, 30, 35, 150);
    color: #FFFFFF;
    border: 1px solid {BORDER_DIM};
    border-radius: 12px;
    padding: 13px 24px;
    font-size: 15px;
    font-weight: 900;
}}
QPushButton#CampaignOutline:hover {{
    background: rgba(50, 50, 60, 200);
    border: 1px solid {BORDER_GLOW};
}}
QFrame#ActiveTracker {{
    background: rgba(255, 255, 255, 5);
    border: 1px solid rgba(255, 255, 255, 15);
    border-radius: 24px;
}}
QLabel#TrackerStatus {{
    background: rgba(0, 0, 0, 125);
    border: 1px solid rgba(255, 255, 255, 18);
    border-radius: 16px;
    color: #FFFFFF;
    padding: 6px 14px;
    font-size: 12px;
    font-weight: 800;
}}
QFrame#TrackerImage {{
    background: #050506;
    border: none;
    border-radius: 4px;
}}
QLabel#TrackerTitle {{
    font-size: 22px;
    font-weight: 900;
}}
QPushButton#TrackerPrimary {{
    background: {BUTTON_GOLD};
    color: #FFFFFF;
    border: 1px solid #FFE885;
    border-radius: 13px;
    padding: 15px 24px;
    font-size: 15px;
    font-weight: 900;
}}
QPushButton#TrackerPrimary:hover {{
    background: {BUTTON_GOLD_HOVER};
    color: #FFFFFF;
    border: 1px solid #FFFFFF;
}}
QPushButton#TrackerPrimary:pressed {{
    background: {BUTTON_GOLD_PRESSED};
    color: #FFFFFF;
}}
QPushButton#TrackerOutline {{
    background: rgba(30, 30, 35, 150);
    border: 1px solid {BORDER_DIM};
    color: #FFFFFF;
    border-radius: 13px;
    padding: 15px 24px;
    font-size: 15px;
    font-weight: 800;
}}
QPushButton#TrackerOutline:hover {{
    background: rgba(50, 50, 60, 200);
    border: 1px solid {BORDER_GLOW};
}}
QPushButton#TrackerOutline:disabled {{
    color: rgba(255, 255, 255, 110);
    background: rgba(255, 255, 255, 7);
}}
QTableWidget#HistoryTable {{
    background: rgba(255, 255, 255, 5);
    border: 1px solid rgba(255, 255, 255, 15);
    border-radius: 16px;
    gridline-color: rgba(255, 255, 255, 0);
}}
QTableWidget#HistoryTable::item {{
    border-bottom: 1px solid rgba(255, 255, 255, 12);
    padding: 10px 18px;
}}
QTableWidget#HistoryTable QHeaderView::section {{
    background: rgba(0, 0, 0, 55);
    color: {TEXT_MUTED};
    border: none;
    border-bottom: 1px solid rgba(255, 255, 255, 11);
    padding: 16px 18px;
    font-size: 12px;
    font-weight: 900;
}}
QPushButton#IconOnly {{
    background: rgba(30, 30, 35, 150);
    color: {TEXT_MUTED};
    padding: 6px;
    border: 1px solid rgba(255, 255, 255, 10);
    border-radius: 8px;
    font-size: 18px;
}}
QPushButton#IconOnly:hover {{
    background: rgba(50, 50, 60, 200);
    color: #FFFFFF;
    border: 1px solid {BORDER_DIM};
}}
QCheckBox {{
    color: #FFFFFF;
    font-size: 16px;
    spacing: 10px;
}}
QCheckBox::indicator {{
    width: 18px;
    height: 18px;
    border-radius: 4px;
    border: 1px solid rgba(255, 255, 255, 115);
    background: transparent;
}}
QCheckBox::indicator:checked {{
    background: {ACCENT};
    border: 1px solid {ACCENT};
}}
QFrame#BookingDialog {{
    background: #050506;
    border: 1px solid rgba(255, 255, 255, 18);
    border-radius: 20px;
}}
QFrame#BookingSummary {{
    background: rgba(0, 0, 0, 105);
    border-right: 1px solid {BORDER_DIM};
    border-top-left-radius: 20px;
    border-bottom-left-radius: 20px;
}}
QFrame#BookingMain {{
    background: #070708;
    border-top-right-radius: 20px;
    border-bottom-right-radius: 20px;
}}
QLabel#StepTab {{
    color: {TEXT_MUTED};
    font-size: 16px;
    font-weight: 800;
    padding: 0 6px 12px 6px;
    border-bottom: 3px solid transparent;
}}
QLabel#StepTabActive {{
    color: {ACCENT};
    font-size: 16px;
    font-weight: 900;
    border-bottom: 3px solid {ACCENT};
    padding: 0 6px 12px 6px;
}}
QFrame#BookingInput {{
    background: rgba(0, 0, 0, 95);
    border: 1px solid rgba(255, 255, 255, 15);
    border-radius: 13px;
}}
QFrame#PremiumToggle {{
    background: #151517;
    border: 1px solid rgba(255, 255, 255, 18);
    border-radius: 16px;
}}
QLabel#TogglePrice {{
    color: {ACCENT};
    font-size: 21px;
    font-weight: 900;
}}
QFrame#CreditCard {{
    background: #202026;
    border: 1px solid rgba(255, 255, 255, 35);
    border-radius: 16px;
}}
QPushButton#CloseRound {{
    background: #242426;
    color: #FFFFFF;
    border-radius: 24px;
    font-size: 28px;
    font-weight: 800;
    padding: 0;
}}
QPushButton#WhiteAction {{
    background: {BUTTON_GOLD};
    color: #FFFFFF;
    border-radius: 13px;
    padding: 14px 30px;
    font-weight: 900;
}}
QPushButton#PayAction {{
    background: #047857;
    color: #FFFFFF;
    border-radius: 13px;
    padding: 14px 30px;
    font-weight: 900;
}}
"""


def pretty(value: str) -> str:
    mapping = {
        "Musait": "Müsait",
        "Kirada": "Kirada",
        "Onaylandi": "Onaylandı",
        "Tamamlandi": "Tamamlandı",
        "Luks SUV": "Lüks SUV",
        "Tum Araclar": "Tüm Araçlar",
        "Tum Musteriler": "Tüm Müşteriler",
        "Elite Uyeler": "Elite Üyeler",
        "Standart Member": "Standart Member",
        "Dogrulandi": "Doğrulandı",
        "Inceleniyor": "İnceleniyor",
    }
    return mapping.get(value, value)


def money(value: int | float) -> str:
    return "₺" + f"{int(value):,}".replace(",", ".")


MONTHS_SHORT = ["Oca", "Şub", "Mar", "Nis", "May", "Haz", "Tem", "Ağu", "Eyl", "Eki", "Kas", "Ara"]
MONTHS_LONG = [
    "Ocak",
    "Şubat",
    "Mart",
    "Nisan",
    "Mayıs",
    "Haziran",
    "Temmuz",
    "Ağustos",
    "Eylül",
    "Ekim",
    "Kasım",
    "Aralık",
]


def parse_iso_date(value: str) -> date:
    return datetime.fromisoformat(value).date()


def short_day_month(value: str) -> str:
    parsed = parse_iso_date(value)
    return f"{parsed.day} {MONTHS_SHORT[parsed.month - 1]}"


def long_day_month(value: str) -> str:
    parsed = parse_iso_date(value)
    return f"{parsed.day} {MONTHS_LONG[parsed.month - 1]}"


def long_date(value: str) -> str:
    parsed = parse_iso_date(value)
    return f"{parsed.day} {MONTHS_LONG[parsed.month - 1]} {parsed.year}"


def date_range_label(pickup_date: str, dropoff_date: str) -> str:
    start = parse_iso_date(pickup_date)
    end = parse_iso_date(dropoff_date)
    start_text = f"{start.day:02d} {MONTHS_SHORT[start.month - 1]}"
    end_text = f"{end.day:02d} {MONTHS_SHORT[end.month - 1]} {end.year}"
    return f"{start_text} - {end_text}"


def campaign_period_label(campaign: dict) -> str:
    starts_at = str(campaign.get("starts_at") or "")
    ends_at = str(campaign.get("ends_at") or "")
    if not starts_at or not ends_at:
        return "Süre belirtilmedi"
    try:
        return f"{long_date(starts_at)} - {long_date(ends_at)}"
    except ValueError:
        return f"{starts_at} - {ends_at}"


def campaign_day_numbers(campaign: dict) -> tuple[str, str]:
    try:
        start = parse_iso_date(str(campaign.get("starts_at") or date.today().isoformat()))
        end = parse_iso_date(str(campaign.get("ends_at") or date.today().isoformat()))
    except ValueError:
        return "00", "00"
    days_left = max(0, (end - date.today()).days)
    duration = max(1, (end - start).days + 1)
    return f"{days_left:02d}", f"{duration:02d}"


def reservation_code(reservation: dict) -> str:
    model = reservation.get("car_model", "")
    if model == "Phantom R Coupe":
        return "#NX-8829"
    if model == "Voltara E-Type":
        return "#NX-7431"
    return f"#NX-{int(reservation['id']):04d}"


def reservation_plate(reservation: dict) -> str:
    model = reservation.get("car_model", "")
    if model == "Atlas Titan V8":
        return "34 NEX 01"
    if model == "Phantom R Coupe":
        return "34 NX 8829"
    if model == "Voltara E-Type":
        return "34 NX 7431"
    return f"34 SZC {int(reservation['id']):02d}"


def clear_layout(layout) -> None:
    while layout.count():
        item = layout.takeAt(0)
        widget = item.widget()
        child = item.layout()
        if widget:
            widget.setParent(None)
            widget.deleteLater()
        elif child:
            clear_layout(child)


def repolish_widget_tree(widget: QWidget) -> None:
    targets = [widget, *widget.findChildren(QWidget)]
    for target in targets:
        if isinstance(target, QPushButton):
            target.setFocusPolicy(Qt.NoFocus)
        style = target.style()
        style.unpolish(target)
        style.polish(target)
        target.update()


def card_frame(object_name: str = "Card") -> QFrame:
    frame = QFrame()
    frame.setObjectName(object_name)
    frame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
    return frame


def title_label(text: str, object_name: str = "SectionTitle") -> QLabel:
    label = QLabel(text)
    label.setObjectName(object_name)
    label.setWordWrap(True)
    return label


def muted_label(text: str, small: bool = False) -> QLabel:
    label = QLabel(text)
    label.setObjectName("SmallMuted" if small else "Muted")
    label.setWordWrap(True)
    return label


def image_label(path: Path, width: int, height: int, mode: Qt.AspectRatioMode = Qt.KeepAspectRatio) -> QLabel:
    label = QLabel()
    label.setAlignment(Qt.AlignCenter)
    label.setMinimumSize(width, height)
    label.setMaximumHeight(height)
    if path.exists():
        pixmap = QPixmap(str(path)).scaled(width, height, mode, Qt.SmoothTransformation)
        label.setPixmap(pixmap)
    else:
        label.setText("SIZCAR")
        label.setStyleSheet(f"background: rgba(226,185,97,0.08); color: {ACCENT}; border-radius: 14px;")
    return label


def _cover_rect(source_size: QSize, target_size: QSize):
    scaled = source_size.scaled(target_size, Qt.KeepAspectRatioByExpanding)
    x = (target_size.width() - scaled.width()) // 2
    y = (target_size.height() - scaled.height()) // 2
    return x, y, scaled


class CoverImageLabel(QLabel):
    def __init__(self, path: Path, min_height: int = 200, opacity: float = 1.0) -> None:
        super().__init__()
        self.pixmap_source = QPixmap(str(path)) if path.exists() else QPixmap()
        self.opacity = opacity
        self.setMinimumHeight(min_height)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.setObjectName("CardImage")

    def paintEvent(self, event) -> None:  # noqa: N802 - Qt naming
        painter = QPainter(self)
        painter.setRenderHint(QPainter.SmoothPixmapTransform, True)
        painter.fillRect(self.rect(), QColor("#0A0A0C"))
        if not self.pixmap_source.isNull():
            x, y, scaled = _cover_rect(self.pixmap_source.size(), self.size())
            painter.setOpacity(self.opacity)
            pixmap = self.pixmap_source.scaled(scaled, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
            painter.drawPixmap(x, y, pixmap)
            painter.setOpacity(1.0)
        else:
            painter.setPen(QColor(ACCENT))
            painter.drawText(self.rect(), Qt.AlignCenter, "SIZCAR")
        painter.end()


class RoundImageLabel(QLabel):
    def __init__(self, path: Path, size: int) -> None:
        super().__init__()
        self.image_path = Path(path)
        self.pixmap_source = QPixmap()
        self.setFixedSize(size, size)
        self.set_image(path)

    def set_image(self, path: Path) -> None:
        self.image_path = Path(path)
        self.pixmap_source = QPixmap(str(path)) if path.exists() else QPixmap()
        self.update()

    def paintEvent(self, event) -> None:  # noqa: N802 - Qt naming
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing, True)
        painter.setRenderHint(QPainter.SmoothPixmapTransform, True)
        painter.fillRect(self.rect(), QColor(0, 0, 0, 0))
        inner = self.rect().adjusted(8, 8, -8, -8)
        if not self.pixmap_source.isNull():
            x, y, scaled = _cover_rect(self.pixmap_source.size(), inner.size())
            pixmap = self.pixmap_source.scaled(scaled, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
            painter.drawPixmap(inner.x() + x, inner.y() + y, pixmap)
        else:
            painter.setPen(QColor(ACCENT))
            painter.drawText(inner, Qt.AlignCenter, "S")
        painter.setBrush(QColor(0, 0, 0, 0))
        painter.setPen(QPen(QColor(255, 255, 255, 22), 2))
        painter.drawEllipse(self.rect().adjusted(3, 3, -3, -3))
        painter.setPen(QPen(QColor(226, 185, 97, 28), 1))
        painter.drawEllipse(self.rect().adjusted(6, 6, -6, -6))
        painter.end()


class HeroFrame(QFrame):
    def __init__(self, image_path: Path) -> None:
        super().__init__()
        self.setObjectName("Hero")
        self.pixmap_source = QPixmap(str(image_path)) if image_path.exists() else QPixmap()
        self.setFixedHeight(572)

    def paintEvent(self, event) -> None:  # noqa: N802 - Qt naming
        painter = QPainter(self)
        painter.setRenderHint(QPainter.SmoothPixmapTransform, True)
        painter.fillRect(self.rect(), QColor("#0A0A0C"))
        if not self.pixmap_source.isNull():
            x, y, scaled = _cover_rect(self.pixmap_source.size(), self.size())
            pixmap = self.pixmap_source.scaled(scaled, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
            painter.setOpacity(0.30)
            painter.drawPixmap(x, y + 28, pixmap)
            painter.setOpacity(1.0)
        painter.fillRect(self.rect(), QColor(0, 0, 0, 112))
        painter.fillRect(self.rect().adjusted(0, self.height() - 190, 0, 0), QColor(0, 0, 0, 78))
        painter.setPen(QColor(255, 255, 255, 6))
        grid = 120
        for x in range(0, self.width(), grid):
            painter.drawLine(x, 0, x, self.height())
        painter.setPen(QColor(226, 185, 97, 20))
        painter.drawEllipse(self.width() // 2 - 310, -360, 620, 620)
        painter.end()


class CampaignHeroFrame(QFrame):
    def __init__(self, image_path: Path) -> None:
        super().__init__()
        self.setObjectName("CampaignHero")
        self.pixmap_source = QPixmap(str(image_path)) if image_path.exists() else QPixmap()
        self.setMinimumHeight(394)
        self.setAttribute(Qt.WA_StyledBackground, True)

    def paintEvent(self, event) -> None:  # noqa: N802 - Qt naming
        painter = QPainter(self)
        painter.setRenderHint(QPainter.SmoothPixmapTransform, True)
        painter.fillRect(self.rect(), QColor("#070708"))
        if not self.pixmap_source.isNull():
            x, y, scaled = _cover_rect(self.pixmap_source.size(), self.size())
            pixmap = self.pixmap_source.scaled(scaled, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
            painter.setOpacity(0.58)
            painter.drawPixmap(x, y, pixmap)
            painter.setOpacity(1.0)
        painter.fillRect(self.rect(), QColor(0, 0, 0, 92))
        painter.fillRect(self.rect().adjusted(0, 0, -self.width() // 2, 0), QColor(0, 0, 0, 120))
        painter.setPen(QColor(255, 255, 255, 7))
        for x in range(0, self.width(), 90):
            painter.drawLine(x, 0, x, self.height())
        painter.end()


class CoverImageFrame(QFrame):
    def __init__(self, path: Path, min_height: int = 190, opacity: float = 1.0) -> None:
        super().__init__()
        self.pixmap_source = QPixmap(str(path)) if path.exists() else QPixmap()
        self.opacity = opacity
        self.setMinimumHeight(min_height)
        self.setFixedHeight(min_height)
        self.setObjectName("FleetImage")

    def paintEvent(self, event) -> None:  # noqa: N802 - Qt naming
        painter = QPainter(self)
        painter.setRenderHint(QPainter.SmoothPixmapTransform, True)
        painter.fillRect(self.rect(), QColor("#0A0A0C"))
        if not self.pixmap_source.isNull():
            x, y, scaled = _cover_rect(self.pixmap_source.size(), self.size())
            pixmap = self.pixmap_source.scaled(scaled, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
            painter.setOpacity(self.opacity)
            painter.drawPixmap(x, y, pixmap)
            painter.setOpacity(1.0)
        painter.fillRect(self.rect(), QColor(0, 0, 0, 25))
        painter.end()


class ActiveTrackerFrame(QFrame):
    def __init__(self) -> None:
        super().__init__()
        self.setObjectName("ActiveTracker")
        self.setMinimumHeight(420)
        self.setAttribute(Qt.WA_StyledBackground, True)

    def paintEvent(self, event) -> None:  # noqa: N802 - Qt naming
        super().paintEvent(event)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing, True)
        painter.setPen(QPen(QColor(255, 255, 255, 8), 1))
        grid = 46
        for x in range(0, self.width(), grid):
            painter.drawLine(x, 0, x, self.height())
        for y in range(0, self.height(), grid):
            painter.drawLine(0, y, self.width(), y)
        painter.setPen(Qt.NoPen)
        painter.setBrush(QColor(226, 185, 97, 11))
        painter.drawEllipse(self.width() // 2 - 380, self.height() // 2 - 250, 760, 500)
        painter.setBrush(QColor(20, 28, 42, 34))
        painter.drawEllipse(self.width() // 2 - 560, -260, 1120, 520)
        painter.end()


class RentalTimeline(QWidget):
    def __init__(self, pickup_date: str, dropoff_date: str) -> None:
        super().__init__()
        self.pickup_date = pickup_date
        self.dropoff_date = dropoff_date
        self.setMinimumHeight(105)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

    def paintEvent(self, event) -> None:  # noqa: N802 - Qt naming
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing, True)
        y = 33
        left = 44
        right = max(left + 320, self.width() - 44)
        middle = (left + right) // 2

        painter.setPen(QPen(QColor(255, 255, 255, 28), 2))
        painter.drawLine(left, y, right, y)
        painter.setPen(QPen(QColor(ACCENT), 2))
        painter.drawLine(left, y, middle, y)

        self._draw_node(painter, left, y, "done")
        self._draw_node(painter, middle, y, "active")
        self._draw_node(painter, right, y, "pending")

        self._draw_text_pair(painter, left, y + 20, "Teslim Alındı", long_day_month(self.pickup_date))
        self._draw_text_pair(painter, middle, y + 20, "Şu An", "Kullanımda")
        self._draw_text_pair(painter, right, y + 20, "İade", long_day_month(self.dropoff_date))
        painter.end()

    def _draw_node(self, painter: QPainter, x: int, y: int, state: str) -> None:
        if state == "done":
            painter.setPen(QPen(QColor(ACCENT), 2))
            painter.setBrush(QColor(ACCENT))
            painter.drawEllipse(x - 8, y - 8, 16, 16)
            return
        if state == "active":
            painter.setPen(QPen(QColor(ACCENT), 2))
            painter.setBrush(QColor(0, 0, 0, 0))
            painter.drawEllipse(x - 8, y - 8, 16, 16)
            painter.setPen(Qt.NoPen)
            painter.setBrush(QColor(ACCENT))
            painter.drawEllipse(x - 4, y - 4, 8, 8)
            return
        painter.setPen(QPen(QColor(TEXT_MUTED), 2))
        painter.setBrush(QColor(0, 0, 0, 0))
        painter.drawEllipse(x - 8, y - 8, 16, 16)

    def _draw_text_pair(self, painter: QPainter, x: int, y: int, title: str, subtitle: str) -> None:
        painter.setPen(QColor("#FFFFFF"))
        font = QFont("Segoe UI", 9)
        font.setWeight(QFont.Bold)
        painter.setFont(font)
        painter.drawText(x - 74, y, 148, 22, Qt.AlignHCenter | Qt.AlignTop, title)
        painter.setPen(QColor(TEXT_MUTED))
        small = QFont("Segoe UI", 8)
        painter.setFont(small)
        painter.drawText(x - 74, y + 20, 148, 20, Qt.AlignHCenter | Qt.AlignTop, subtitle)


class LuxuryCalendarPopup(QDialog):
    dateSelected = pyqtSignal(QDate)

    MONTHS = [
        "",
        "Ocak",
        "Şubat",
        "Mart",
        "Nisan",
        "Mayıs",
        "Haziran",
        "Temmuz",
        "Ağustos",
        "Eylül",
        "Ekim",
        "Kasım",
        "Aralık",
    ]
    WEEKDAYS = ["Pzt", "Sal", "Çar", "Per", "Cum", "Cmt", "Paz"]

    def __init__(self, parent: QWidget, selected: QDate, minimum: QDate | None = None) -> None:
        super().__init__(parent)
        self.selected_date = selected
        self.minimum = minimum or QDate.currentDate()
        self.year = selected.year()
        self.month = selected.month()
        self.setWindowFlags(Qt.Popup | Qt.FramelessWindowHint)
        self.setFixedSize(356, 344)
        self.setStyleSheet(
            f"""
            QDialog {{
                background: transparent;
            }}
            QFrame#LuxuryCalendar {{
                background: #050506;
                border: 1px solid rgba(255, 255, 255, 28);
                border-radius: 18px;
            }}
            QLabel#CalendarTitle {{
                color: #FFFFFF;
                font-size: 16px;
                font-weight: 900;
            }}
            QLabel#CalendarWeekday {{
                color: rgba(255, 255, 255, 95);
                font-size: 12px;
                font-weight: 900;
            }}
            QPushButton#CalendarNav {{
                background: rgba(226, 185, 97, 28);
                color: {ACCENT};
                border-radius: 15px;
                font-size: 20px;
                font-weight: 900;
                padding: 0;
            }}
            QPushButton#CalendarNav:hover {{
                background: rgba(226, 185, 97, 58);
            }}
            QPushButton#CalendarNav:disabled {{
                background: rgba(255, 255, 255, 8);
                color: rgba(255, 255, 255, 45);
            }}
            QPushButton#CalendarDay {{
                background: transparent;
                border: 1px solid transparent;
                border-radius: 10px;
                color: #FFFFFF;
                font-size: 14px;
                font-weight: 850;
                padding: 0;
            }}
            QPushButton#CalendarDay:hover {{
                background: rgba(255, 255, 255, 18);
            }}
            QPushButton#CalendarDay[outside="true"] {{
                color: rgba(255, 255, 255, 52);
            }}
            QPushButton#CalendarDay[weekend="true"] {{
                color: #FF6B6B;
            }}
            QPushButton#CalendarDay[today="true"] {{
                border: 1px solid rgba(226, 185, 97, 125);
            }}
            QPushButton#CalendarDay[selected="true"] {{
                background: {BUTTON_GOLD};
                color: #FFFFFF;
                border: 1px solid {ACCENT};
            }}
            QPushButton#CalendarDay:disabled {{
                color: rgba(255, 255, 255, 28);
                background: transparent;
            }}
            """
        )

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        shell = QFrame()
        shell.setObjectName("LuxuryCalendar")
        root.addWidget(shell)
        layout = QVBoxLayout(shell)
        layout.setContentsMargins(16, 14, 16, 16)
        layout.setSpacing(12)

        header = QHBoxLayout()
        self.prev_btn = QPushButton("‹")
        self.prev_btn.setObjectName("CalendarNav")
        self.prev_btn.setFixedSize(30, 30)
        self.prev_btn.clicked.connect(lambda: self._move_month(-1))
        self.title = QLabel()
        self.title.setObjectName("CalendarTitle")
        self.title.setAlignment(Qt.AlignCenter)
        self.next_btn = QPushButton("›")
        self.next_btn.setObjectName("CalendarNav")
        self.next_btn.setFixedSize(30, 30)
        self.next_btn.clicked.connect(lambda: self._move_month(1))
        header.addWidget(self.prev_btn)
        header.addWidget(self.title, 1)
        header.addWidget(self.next_btn)
        layout.addLayout(header)

        weekdays = QGridLayout()
        weekdays.setContentsMargins(0, 0, 0, 0)
        weekdays.setSpacing(4)
        for column, text in enumerate(self.WEEKDAYS):
            label = QLabel(text)
            label.setObjectName("CalendarWeekday")
            label.setAlignment(Qt.AlignCenter)
            weekdays.addWidget(label, 0, column)
        layout.addLayout(weekdays)

        self.days_grid = QGridLayout()
        self.days_grid.setContentsMargins(0, 0, 0, 0)
        self.days_grid.setHorizontalSpacing(5)
        self.days_grid.setVerticalSpacing(5)
        layout.addLayout(self.days_grid)
        self._render_days()

    def _move_month(self, delta: int) -> None:
        first = QDate(self.year, self.month, 1).addMonths(delta)
        self.year = first.year()
        self.month = first.month()
        self._render_days()

    def _render_days(self) -> None:
        clear_layout(self.days_grid)
        self.title.setText(f"{self.MONTHS[self.month]}  {self.year}")
        current_first = QDate(self.year, self.month, 1)
        previous_last = current_first.addDays(-1)
        self.prev_btn.setEnabled(previous_last.toPyDate() >= self.minimum.toPyDate())

        month_calendar = calendar.Calendar(firstweekday=0)
        for row, week in enumerate(month_calendar.monthdatescalendar(self.year, self.month)):
            for column, py_day in enumerate(week):
                q_day = QDate(py_day.year, py_day.month, py_day.day)
                button = QPushButton(str(py_day.day))
                button.setObjectName("CalendarDay")
                button.setFixedSize(42, 34)
                button.setCursor(Qt.PointingHandCursor)
                button.setEnabled(q_day.toPyDate() >= self.minimum.toPyDate())
                button.setProperty("outside", "true" if py_day.month != self.month else "false")
                button.setProperty("weekend", "true" if column >= 5 else "false")
                button.setProperty("today", "true" if q_day == QDate.currentDate() else "false")
                button.setProperty("selected", "true" if q_day == self.selected_date else "false")
                button.clicked.connect(lambda _, selected=q_day: self._select_date(selected))
                self.days_grid.addWidget(button, row, column)

    def _select_date(self, selected: QDate) -> None:
        if selected.toPyDate() < self.minimum.toPyDate():
            return
        self.selected_date = selected
        self.dateSelected.emit(selected)
        self.accept()


class DatePickerButton(QPushButton):
    dateChanged = pyqtSignal(QDate)

    def __init__(self, initial: QDate) -> None:
        super().__init__()
        self._date = initial
        self.setObjectName("DatePicker")
        self.setCursor(Qt.PointingHandCursor)
        self.setStyleSheet("background: transparent; border: none; font-size: 18px; font-weight: 800; text-align: left;")
        self.clicked.connect(self.open_calendar)
        self._sync_text()

    def date(self) -> QDate:
        return self._date

    def setDate(self, value: QDate) -> None:  # noqa: N802 - Qt naming
        self._date = value
        self._sync_text()
        self.dateChanged.emit(value)

    def _sync_text(self) -> None:
        self.setText(self._date.toString("dd.MM.yyyy"))

    def open_calendar(self) -> None:
        dialog = LuxuryCalendarPopup(self, self._date)
        dialog.dateSelected.connect(self.setDate)
        global_pos = self.mapToGlobal(self.rect().bottomLeft())
        dialog.move(global_pos)
        dialog.exec_()


class UserStatusIconButton(QPushButton):
    def __init__(self, active: bool, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.active = active
        self.setObjectName("AdminUserAction")
        self.setFixedSize(34, 34)
        self.setCursor(Qt.PointingHandCursor)

    def paintEvent(self, event) -> None:  # noqa: N802 - Qt naming
        super().paintEvent(event)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        base = QColor(TEXT_MUTED if self.isEnabled() else "#55565C")
        painter.setPen(QPen(base, 2))
        painter.setBrush(Qt.NoBrush)
        painter.drawEllipse(10, 7, 8, 8)
        painter.drawArc(6, 17, 16, 12, 20 * 16, 140 * 16)
        if self.active:
            painter.setPen(QPen(QColor(TEXT_MUTED), 2))
            painter.drawLine(23, 22, 30, 29)
            painter.drawLine(30, 22, 23, 29)
        else:
            painter.setPen(QPen(QColor(ADMIN_GREEN), 2))
            painter.drawLine(22, 26, 25, 29)
            painter.drawLine(25, 29, 31, 20)
        painter.end()


class DateTimePickerButton(DatePickerButton):
    def __init__(self, initial: QDate, selected_time: QTime | None = None) -> None:
        self._time = selected_time or QTime(10, 0)
        super().__init__(initial)
        self.setObjectName("DateTimePicker")
        self.setStyleSheet("background: transparent; border: none; font-size: 16px; font-weight: 800; text-align: left;")
        self._sync_text()

    def time(self) -> QTime:
        return self._time

    def _sync_text(self) -> None:
        self.setText(f"{self._date.toString('dd.MM.yyyy')} {self._time.toString('HH:mm')}")


class ToastMessage(QFrame):
    def __init__(self, parent: QWidget, title: str, message: str, type_: str = "info") -> None:
        super().__init__(parent)
        self.setObjectName("Toast")
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setFixedWidth(360)
        self.setStyleSheet(
            f"""
            QFrame#Toast {{
                background: #141419;
                border: 1px solid rgba(255, 255, 255, 36);
                border-radius: 14px;
            }}
            QLabel#ToastIcon {{
                color: {SUCCESS if type_ == 'success' else ACCENT};
                font-size: 24px;
                font-weight: 900;
                background: transparent;
            }}
            QLabel#ToastTitle {{
                color: #FFFFFF;
                font-size: 15px;
                font-weight: 900;
                background: transparent;
            }}
            QLabel#ToastMessage {{
                color: {TEXT_MUTED};
                font-size: 13px;
                background: transparent;
            }}
            """
        )
        layout = QHBoxLayout(self)
        layout.setContentsMargins(18, 14, 18, 14)
        layout.setSpacing(14)
        icon = QLabel("✓" if type_ == "success" else "◌")
        icon.setObjectName("ToastIcon")
        icon.setFixedWidth(28)
        icon.setAlignment(Qt.AlignTop | Qt.AlignHCenter)
        layout.addWidget(icon)
        text_col = QVBoxLayout()
        text_col.setSpacing(3)
        title_label_widget = QLabel(title)
        title_label_widget.setObjectName("ToastTitle")
        message_label = QLabel(message)
        message_label.setObjectName("ToastMessage")
        message_label.setWordWrap(True)
        text_col.addWidget(title_label_widget)
        text_col.addWidget(message_label)
        layout.addLayout(text_col, 1)

        self.effect = QGraphicsOpacityEffect(self)
        self.setGraphicsEffect(self.effect)
        self.effect.setOpacity(0.0)
        self.fade_in = QPropertyAnimation(self.effect, b"opacity", self)
        self.fade_in.setDuration(220)
        self.fade_in.setStartValue(0.0)
        self.fade_in.setEndValue(1.0)
        self.fade_in.setEasingCurve(QEasingCurve.OutCubic)
        self.fade_out = QPropertyAnimation(self.effect, b"opacity", self)
        self.fade_out.setDuration(260)
        self.fade_out.setStartValue(1.0)
        self.fade_out.setEndValue(0.0)
        self.fade_out.setEasingCurve(QEasingCurve.InCubic)
        self.fade_out.finished.connect(self.deleteLater)

    def show_animated(self) -> None:
        self.adjustSize()
        parent = self.parentWidget()
        if parent:
            x = max(24, parent.width() - self.width() - 30)
            y = max(24, parent.height() - self.height() - 30)
            self.move(x, y)
        self.show()
        self.raise_()
        self.fade_in.start()
        QTimer.singleShot(3600, self.fade_out.start)


class NotificationPopup(QDialog):
    def __init__(self, parent: QWidget, notifications: list[dict], on_mark_read: Callable[[], None]) -> None:
        super().__init__(parent)
        self.notifications = notifications
        self.on_mark_read = on_mark_read
        self.setWindowFlags(Qt.Tool | Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_ShowWithoutActivating, True)
        self.setFixedWidth(340)
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setStyleSheet(
            f"""
            QDialog {{
                background: #0F0F14;
                border: 1px solid rgba(255, 255, 255, 24);
                border-radius: 14px;
            }}
            QLabel#NotifTitle {{
                color: #FFFFFF;
                font-size: 16px;
                font-weight: 900;
            }}
            QLabel#NotifBadge {{
                color: #050505;
                background: {ACCENT};
                border-radius: 10px;
                padding: 3px 8px;
                font-size: 11px;
                font-weight: 900;
            }}
            QFrame#NotifItem, QFrame#NotifItemUnread {{
                border-bottom: 1px solid rgba(255, 255, 255, 10);
                background: transparent;
            }}
            QFrame#NotifItemUnread {{
                background: rgba(226, 185, 97, 18);
            }}
            QLabel#NotifIcon {{
                color: {ACCENT};
                font-size: 20px;
                font-weight: 900;
                background: transparent;
            }}
            QLabel#NotifMessage {{
                color: rgba(255, 255, 255, 215);
                font-size: 13px;
                background: transparent;
            }}
            QLabel#NotifTime {{
                color: {TEXT_MUTED};
                font-size: 11px;
                background: transparent;
            }}
            QLabel#NotifEmptyIcon {{
                color: {TEXT_MUTED};
                font-size: 34px;
                background: transparent;
            }}
            QLabel#NotifEmptyText {{
                color: {TEXT_MUTED};
                font-size: 13px;
                background: transparent;
            }}
            QPushButton#NotifClear {{
                background: transparent;
                color: {ACCENT};
                border: none;
                padding: 10px;
                font-size: 13px;
                font-weight: 800;
            }}
            QPushButton#NotifClear:hover {{
                color: #FFFFFF;
            }}
            """
        )
        self.root = QVBoxLayout(self)
        self.root.setContentsMargins(0, 0, 0, 0)
        self.root.setSpacing(0)
        self.render()

    def render(self, force_empty: bool = False) -> None:
        clear_layout(self.root)
        unread = [notif for notif in self.notifications if not notif.get("is_read")]
        header = QFrame()
        header.setAttribute(Qt.WA_StyledBackground, True)
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(18, 16, 18, 14)
        title = QLabel("Bildirimler")
        title.setObjectName("NotifTitle")
        header_layout.addWidget(title)
        header_layout.addStretch()
        badge = QLabel(f"{len(unread)} Yeni")
        badge.setObjectName("NotifBadge")
        badge.setVisible(bool(unread) and not force_empty)
        header_layout.addWidget(badge)
        self.root.addWidget(header)

        if force_empty or not self.notifications:
            self.root.addWidget(self._empty_state())
        else:
            for notif in self.notifications[:6]:
                self.root.addWidget(self._notification_item(notif))

        footer = QFrame()
        footer_layout = QVBoxLayout(footer)
        footer_layout.setContentsMargins(12, 8, 12, 10)
        clear = QPushButton("Tümünü Okundu İşaretle")
        clear.setObjectName("NotifClear")
        clear.setEnabled(bool(unread) and not force_empty)
        clear.clicked.connect(self._mark_read)
        footer_layout.addWidget(clear)
        self.root.addWidget(footer)
        self.adjustSize()

    def _notification_item(self, notif: dict) -> QWidget:
        item = QFrame()
        item.setObjectName("NotifItemUnread" if not notif.get("is_read") else "NotifItem")
        item.setAttribute(Qt.WA_StyledBackground, True)
        layout = QHBoxLayout(item)
        layout.setContentsMargins(18, 14, 18, 14)
        layout.setSpacing(12)
        icon = QLabel(self._icon_for(notif.get("type", "info")))
        icon.setObjectName("NotifIcon")
        icon.setFixedWidth(24)
        icon.setAlignment(Qt.AlignTop | Qt.AlignHCenter)
        layout.addWidget(icon)
        text_col = QVBoxLayout()
        text_col.setSpacing(4)
        message = QLabel(str(notif.get("message") or notif.get("title") or "Bildirim"))
        message.setObjectName("NotifMessage")
        message.setWordWrap(True)
        time_label = QLabel(self._relative_time(str(notif.get("created_at") or "")))
        time_label.setObjectName("NotifTime")
        text_col.addWidget(message)
        text_col.addWidget(time_label)
        layout.addLayout(text_col, 1)
        return item

    def _empty_state(self) -> QWidget:
        box = QWidget()
        layout = QVBoxLayout(box)
        layout.setContentsMargins(20, 30, 20, 30)
        layout.setSpacing(8)
        icon = QLabel("◌")
        icon.setObjectName("NotifEmptyIcon")
        icon.setAlignment(Qt.AlignCenter)
        text = QLabel("Okunmamış bildiriminiz bulunmuyor.")
        text.setObjectName("NotifEmptyText")
        text.setAlignment(Qt.AlignCenter)
        text.setWordWrap(True)
        layout.addWidget(icon)
        layout.addWidget(text)
        return box

    def _mark_read(self) -> None:
        self.on_mark_read()
        for notif in self.notifications:
            notif["is_read"] = True
        self.render(force_empty=True)

    @staticmethod
    def _icon_for(type_: str) -> str:
        return {"success": "✓", "danger": "!", "warning": "!"}.get(type_, "◌")

    @staticmethod
    def _relative_time(created_at: str) -> str:
        try:
            delta = datetime.now() - datetime.strptime(created_at, "%Y-%m-%d %H:%M:%S")
        except ValueError:
            return "şimdi"
        if delta.days >= 1:
            return f"{delta.days} gün önce"
        hours = delta.seconds // 3600
        if hours:
            return f"{hours} saat önce"
        minutes = max(1, delta.seconds // 60)
        return f"{minutes} dk önce"


class ClickableFrame(QFrame):
    def __init__(self, callback: Callable[[], None] | None = None) -> None:
        super().__init__()
        self.callback = callback
        self.setCursor(Qt.PointingHandCursor)

    def mousePressEvent(self, event) -> None:  # noqa: N802 - Qt naming
        if event.button() == Qt.LeftButton and self.callback:
            self.callback()
            event.accept()
            return
        super().mousePressEvent(event)


class CarCard(ClickableFrame):
    def __init__(
        self,
        db: DatabaseManager,
        car: dict,
        on_view: Callable[[dict], None],
        on_rent: Callable[[dict], None],
        compact: bool = False,
    ) -> None:
        super().__init__(lambda: on_view(car))
        self.setObjectName("Card")
        self.car = car
        self.setMinimumWidth(280)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(12)

        img = image_label(db.image_path(car["image_filename"]), 360, 180 if not compact else 150)
        img.setStyleSheet("border-radius: 16px; background: #08080A;")
        layout.addWidget(img)

        top = QHBoxLayout()
        brand = muted_label(car["brand"].upper(), True)
        rating = QLabel(f"★ {car['rating']:.1f}")
        rating.setStyleSheet(f"color: {ACCENT}; font-weight: 700;")
        top.addWidget(brand)
        top.addStretch()
        top.addWidget(rating)
        layout.addLayout(top)

        name = title_label(car["model"], "Title" if compact else "SectionTitle")
        name.setStyleSheet("font-size: 19px;")
        layout.addWidget(name)

        specs = muted_label(
            f"{car['year']}  •  {car['transmission']}  •  {pretty(car['fuel'])}  •  {car['seats']} Koltuk",
            True,
        )
        layout.addWidget(specs)

        bottom = QHBoxLayout()
        price = QLabel(f"{money(car['daily_price'])} <span style='color:{TEXT_MUTED}; font-size:12px;'>/gün</span>")
        price.setTextFormat(Qt.RichText)
        price.setStyleSheet("font-size: 20px; font-weight: 800;")
        rent_btn = QPushButton("Kirala")
        rent_btn.setObjectName("Primary")
        rent_btn.clicked.connect(lambda: on_rent(car))
        fav_btn = QPushButton("♡")
        fav_btn.setCheckable(True)
        fav_btn.setFixedSize(40, 38)
        fav_btn.clicked.connect(lambda checked: fav_btn.setText("♥" if checked else "♡"))
        bottom.addWidget(price)
        bottom.addStretch()
        bottom.addWidget(fav_btn)
        bottom.addWidget(rent_btn)
        layout.addLayout(bottom)


class HomeFleetCard(ClickableFrame):
    def __init__(self, db: DatabaseManager, car: dict, on_view: Callable[[dict], None]) -> None:
        super().__init__(lambda: on_view(car))
        self.setObjectName("HomeFleetCard")
        self.setMinimumWidth(240)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        img = CoverImageLabel(db.image_path(car["image_filename"]), 200)
        layout.addWidget(img)

        body = QFrame()
        body_layout = QVBoxLayout(body)
        body_layout.setContentsMargins(24, 20, 24, 22)
        body_layout.setSpacing(8)
        row = QHBoxLayout()
        name = QLabel(car["model"])
        name.setObjectName("HomeCardName")
        price = QLabel(f"{money(car['daily_price'])} <span style='color:rgba(255,255,255,76); font-size:12px;'>/gün</span>")
        price.setObjectName("HomeCardPrice")
        price.setTextFormat(Qt.RichText)
        row.addWidget(name)
        row.addStretch()
        row.addWidget(price)
        body_layout.addLayout(row)

        specs = QLabel(f"{car['year']}  •  {car['transmission']}  •  {pretty(car['fuel'])}  •  {car['seats']} Koltuk")
        specs.setObjectName("SpecsText")
        body_layout.addWidget(specs)
        layout.addWidget(body)


class FleetCarCard(ClickableFrame):
    def __init__(self, db: DatabaseManager, car: dict, on_view: Callable[[dict], None], on_rent: Callable[[dict], None]) -> None:
        super().__init__(lambda: on_view(car))
        self.setObjectName("FleetCard")
        self.setMinimumWidth(310)
        self.setMaximumWidth(370)
        self.setFixedHeight(492)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        image_box = CoverImageFrame(db.image_path(car["image_filename"]), 190)
        image_layout = QVBoxLayout(image_box)
        image_layout.setContentsMargins(14, 12, 14, 0)
        badge_row = QHBoxLayout()
        rating = QLabel(f"★ {car['rating']:.1f}")
        rating.setObjectName("BadgePill")
        heart = QPushButton("♡")
        heart.setObjectName("HeartButton")
        heart.setCheckable(True)
        heart.setFixedSize(30, 30)
        heart.clicked.connect(lambda checked: heart.setText("♥" if checked else "♡"))
        badge_row.addWidget(rating)
        badge_row.addStretch()
        badge_row.addWidget(heart)
        image_layout.addLayout(badge_row)
        image_layout.addStretch()
        layout.addWidget(image_box)

        body = QVBoxLayout()
        body.setContentsMargins(22, 18, 22, 20)
        body.setSpacing(10)

        brand = QLabel(car["brand"].upper())
        brand.setObjectName("BrandText")
        body.addWidget(brand)

        display_name = {
            "Atlas Titan V8": "Titan V8 SUV",
            "Voltara E-Type": "E-Type Sedan",
        }.get(car["model"], car["model"])
        name = QLabel(display_name)
        name.setObjectName("FleetCarName")
        body.addWidget(name)

        body.addWidget(self._separator())

        specs_grid = QGridLayout()
        specs_grid.setHorizontalSpacing(22)
        specs_grid.setVerticalSpacing(10)
        spec_items = [
            ("▣", str(car["year"])),
            ("⚙", car["transmission"]),
            ("ϟ" if car["fuel"] == "Elektrik" else "▥", pretty(car["fuel"])),
            ("♙", f"{car['seats']} Koltuk"),
        ]
        for index, (icon_text, value) in enumerate(spec_items):
            specs_grid.addWidget(self._spec_widget(icon_text, value), index // 2, index % 2)
        body.addLayout(specs_grid)
        body.addWidget(self._separator())
        body.addStretch()

        bottom = QHBoxLayout()
        price = QLabel(f"{money(car['daily_price'])}<span style='color:{TEXT_MUTED}; font-size:13px;'>/gün</span>")
        price.setObjectName("FleetPrice")
        price.setTextFormat(Qt.RichText)
        rent_btn = QPushButton("Kirala")
        rent_btn.setObjectName("RentMini")
        rent_btn.clicked.connect(lambda: on_rent(car))
        bottom.addWidget(price)
        bottom.addStretch()
        bottom.addWidget(rent_btn)
        body.addLayout(bottom)
        layout.addLayout(body)

    def _separator(self) -> QFrame:
        sep = QFrame()
        sep.setFrameShape(QFrame.HLine)
        sep.setStyleSheet(f"background: {BORDER_DIM}; max-height: 1px;")
        return sep

    def _spec_widget(self, icon_text: str, value: str) -> QWidget:
        box = QFrame()
        box.setObjectName("SpecBox")
        layout = QVBoxLayout(box)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(3)
        icon = QLabel(icon_text)
        icon.setObjectName("SpecIcon")
        icon.setAlignment(Qt.AlignCenter)
        val = QLabel(value)
        val.setObjectName("SpecValue")
        val.setAlignment(Qt.AlignCenter)
        layout.addWidget(icon)
        layout.addWidget(val)
        return box


class CarDetailDialog(QDialog):
    def __init__(self, parent: QWidget, db: DatabaseManager, car: dict, rent_callback: Callable[[dict], None]) -> None:
        super().__init__(parent)
        self.car = car
        self.rent_callback = rent_callback
        self.setWindowTitle(car["model"])
        self.setModal(True)
        self.resize(920, 560)
        self.setStyleSheet(APP_QSS)

        root = QHBoxLayout(self)
        root.setContentsMargins(24, 24, 24, 24)
        root.setSpacing(24)

        left = card_frame()
        left_layout = QVBoxLayout(left)
        left_layout.addWidget(image_label(db.image_path(car["image_filename"]), 440, 360))
        root.addWidget(left, 5)

        right = card_frame()
        layout = QVBoxLayout(right)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(16)
        layout.addWidget(muted_label(car["brand"].upper(), True))
        layout.addWidget(title_label(car["model"], "Title"))
        layout.addWidget(
            muted_label(
                "Bu eşsiz araçla sınırları zorlayın. Size özel hazırlanmış premium bir sürüş deneyimi, lüks ve konforun buluşma noktası."
            )
        )

        specs = QGridLayout()
        spec_items = [
            ("Maksimum Hız", car["top_speed"]),
            ("0-100", car["acceleration"]),
            ("Motor", pretty(car["engine"])),
            ("Kapasite", f"{car['seats']} Kişi"),
        ]
        for index, (label, value) in enumerate(spec_items):
            box = card_frame()
            box.setStyleSheet(f"QFrame#Card {{ background: rgba(255,255,255,0.04); border: 1px solid {BORDER_DIM}; border-radius: 14px; }}")
            box_layout = QVBoxLayout(box)
            value_label = QLabel(value)
            value_label.setStyleSheet(f"font-size: 17px; font-weight: 800; color: {ACCENT};")
            box_layout.addWidget(value_label)
            box_layout.addWidget(muted_label(label, True))
            specs.addWidget(box, index // 2, index % 2)
        layout.addLayout(specs)
        layout.addStretch()

        footer = QHBoxLayout()
        price = QLabel(f"{money(car['daily_price'])}<span style='color:{TEXT_MUTED}; font-size:12px;'>/gün</span>")
        price.setTextFormat(Qt.RichText)
        price.setStyleSheet("font-size: 28px; font-weight: 800;")
        rent = QPushButton("Hemen Kirala")
        rent.setObjectName("Primary")
        rent.clicked.connect(self._rent)
        footer.addWidget(price)
        footer.addStretch()
        footer.addWidget(rent)
        layout.addLayout(footer)
        root.addWidget(right, 5)

    def _rent(self) -> None:
        self.accept()
        self.rent_callback(self.car)


class BookingDialog(QDialog):
    def __init__(self, parent: QWidget, db: DatabaseManager, user: dict, car: dict) -> None:
        super().__init__(parent)
        self.db = db
        self.user = user
        self.car = car
        self.step = 0
        self.setWindowTitle("Rezervasyon")
        self.setModal(True)
        self.resize(1040, 660)
        self.setStyleSheet(APP_QSS)

        root = QHBoxLayout(self)
        root.setContentsMargins(22, 22, 22, 22)
        root.setSpacing(22)

        summary = card_frame()
        summary.setFixedWidth(340)
        s_layout = QVBoxLayout(summary)
        s_layout.setContentsMargins(28, 28, 28, 28)
        s_layout.setSpacing(14)
        s_layout.addWidget(title_label("Rezervasyon Özeti", "SectionTitle"))
        s_layout.addWidget(image_label(db.image_path(car["image_filename"]), 280, 170))
        s_layout.addWidget(title_label(car["model"], "Title"))
        s_layout.addWidget(muted_label(car["brand"], True))
        s_layout.addStretch()
        self.base_label = self._summary_row(s_layout, "Günlük Ücret", money(car["daily_price"]))
        self.days_label = self._summary_row(s_layout, "Süre", "1 Gün")
        self.days_total_label = self._summary_row(s_layout, "Ara Toplam", money(car["daily_price"]))
        self.extras_label = self._summary_row(s_layout, "Ek Hizmetler", money(0))
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet(f"color: {BORDER_DIM};")
        s_layout.addWidget(line)
        self.total_label = self._summary_row(s_layout, "Toplam Tutar", money(car["daily_price"]), total=True)
        root.addWidget(summary)

        right = card_frame()
        r_layout = QVBoxLayout(right)
        r_layout.setContentsMargins(32, 32, 32, 32)
        r_layout.setSpacing(20)
        self.step_tabs = QLabel("1. Tarih & Konum     2. Ekstra     3. Ödeme")
        self.step_tabs.setStyleSheet(f"color: {ACCENT}; font-weight: 800;")
        r_layout.addWidget(self.step_tabs)

        self.pages = QStackedWidget()
        self.pages.addWidget(self._date_page())
        self.pages.addWidget(self._extras_page())
        self.pages.addWidget(self._payment_page())
        r_layout.addWidget(self.pages, 1)

        footer = QHBoxLayout()
        self.prev_btn = QPushButton("Geri")
        self.prev_btn.setObjectName("Outline")
        self.prev_btn.clicked.connect(self.prev_step)
        self.next_btn = QPushButton("İleri")
        self.next_btn.setObjectName("Primary")
        self.next_btn.clicked.connect(self.next_step)
        self.submit_btn = QPushButton("Ödemeyi Tamamla")
        self.submit_btn.setObjectName("Primary")
        self.submit_btn.clicked.connect(self.submit)
        footer.addWidget(self.prev_btn)
        footer.addStretch()
        footer.addWidget(self.next_btn)
        footer.addWidget(self.submit_btn)
        r_layout.addLayout(footer)
        root.addWidget(right, 1)
        self.refresh_step()
        self.calculate()

    def _summary_row(self, parent: QVBoxLayout, label_text: str, value_text: str, total: bool = False) -> QLabel:
        row = QHBoxLayout()
        label = muted_label(label_text, False)
        value = QLabel(value_text)
        value.setStyleSheet(f"font-size: {'22px' if total else '15px'}; font-weight: 800; color: {ACCENT if total else '#FFFFFF'};")
        row.addWidget(label)
        row.addStretch()
        row.addWidget(value)
        parent.addLayout(row)
        return value

    def _date_page(self) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.addWidget(title_label("Sürüşünüzü Planlayın", "SectionTitle"))
        form = QFormLayout()
        self.location = QLineEdit("Sizcar Ana Merkez (İstanbul)")
        self.pickup = DatePickerButton(QDate.currentDate())
        self.dropoff = DatePickerButton(QDate.currentDate().addDays(1))
        self.pickup_time = self._time_combo("10:00")
        self.dropoff_time = self._time_combo("10:00")
        self.pickup.dateChanged.connect(self.calculate)
        self.dropoff.dateChanged.connect(self.calculate)
        form.addRow("Alış & İade Lokasyonu", self.location)
        form.addRow("Alış Tarihi", self.pickup)
        form.addRow("İade Tarihi", self.dropoff)
        form.insertRow(2, "Alış Saati", self.pickup_time)
        form.insertRow(4, "İade Saati", self.dropoff_time)
        layout.addLayout(form)
        layout.addStretch()
        return page

    def _time_combo(self, default: str = "10:00") -> QComboBox:
        combo = QComboBox()
        combo.addItems(BOOKING_TIME_OPTIONS)
        combo.setCurrentText(default if default in BOOKING_TIME_OPTIONS else BOOKING_TIME_OPTIONS[0])
        combo.currentTextChanged.connect(self.calculate)
        return combo

    def _extras_page(self) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.addWidget(title_label("Premium Hizmetler", "SectionTitle"))
        self.extra_valet = QCheckBox("VIP Vale Teslimatı   +₺1.500")
        self.extra_insurance = QCheckBox("Tam Kapsamlı Kasko   +₺2.000 / gün")
        self.extra_driver = QCheckBox("Ek Sürücü   +₺500 / gün")
        for chk in (self.extra_valet, self.extra_insurance, self.extra_driver):
            chk.setStyleSheet("padding: 18px; background: rgba(255,255,255,0.04); border-radius: 14px;")
            chk.stateChanged.connect(self.calculate)
            layout.addWidget(chk)
        layout.addStretch()
        return page

    def _payment_page(self) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.addWidget(title_label("Ödeme Bilgileri", "SectionTitle"))
        card = card_frame()
        card.setStyleSheet(
            f"QFrame#Card {{ background: qlineargradient(x1:0,y1:0,x2:1,y2:1, stop:0 #18181F, stop:1 rgba(226,185,97,0.22)); border-radius: 20px; }}"
        )
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(24, 24, 24, 24)
        card_layout.addWidget(QLabel("SIZCAR ELITE CARD"))
        number = QLabel("••••  ••••  ••••  ••••")
        number.setStyleSheet("font-size: 24px; letter-spacing: 3px;")
        card_layout.addWidget(number)
        card_layout.addWidget(muted_label("KART SAHİBİ       AA/YY", True))
        layout.addWidget(card)
        form = QFormLayout()
        self.cc_name = QLineEdit()
        self.cc_number = QLineEdit()
        self.cc_exp = QLineEdit()
        self.cc_cvv = QLineEdit()
        self.cc_cvv.setEchoMode(QLineEdit.Password)
        form.addRow("Kart Üzerindeki İsim", self.cc_name)
        form.addRow("Kart Numarası", self.cc_number)
        form.addRow("Son Kullanma", self.cc_exp)
        form.addRow("CVV", self.cc_cvv)
        layout.addLayout(form)
        layout.addStretch()
        return page

    def calculate(self) -> None:
        try:
            days = self.db.rental_days_for_interval(
                self.pickup.date().toString("yyyy-MM-dd"),
                self.pickup_time.currentText(),
                self.dropoff.date().toString("yyyy-MM-dd"),
                self.dropoff_time.currentText(),
            )
        except ValueError:
            days = 1
        daily_total = self.car["daily_price"] * days
        extras = 0
        if getattr(self, "extra_valet", None) and self.extra_valet.isChecked():
            extras += 1500
        if getattr(self, "extra_insurance", None) and self.extra_insurance.isChecked():
            extras += 2000 * days
        if getattr(self, "extra_driver", None) and self.extra_driver.isChecked():
            extras += 500 * days
        total = daily_total + extras
        self.days_label.setText(f"{days} Gün")
        self.days_total_label.setText(money(daily_total))
        self.extras_label.setText(money(extras))
        self.total_label.setText(money(total))
        self.current_days = days
        self.current_extras = extras
        self.current_total = total

    def refresh_step(self) -> None:
        self.pages.setCurrentIndex(self.step)
        self.prev_btn.setVisible(self.step > 0)
        self.next_btn.setVisible(self.step < 2)
        self.submit_btn.setVisible(self.step == 2)
        labels = ["1. Tarih & Konum", "2. Ekstra", "3. Ödeme"]
        self.step_tabs.setText("     ".join(f"<span style='color:{ACCENT if i == self.step else TEXT_MUTED};'>{text}</span>" for i, text in enumerate(labels)))

    def next_step(self) -> None:
        self.step = min(2, self.step + 1)
        self.refresh_step()

    def prev_step(self) -> None:
        self.step = max(0, self.step - 1)
        self.refresh_step()

    def submit(self) -> None:
        pickup_date = self.pickup.date().toString("yyyy-MM-dd")
        dropoff_date = self.dropoff.date().toString("yyyy-MM-dd")
        pickup_time = self.pickup_time.currentText()
        dropoff_time = self.dropoff_time.currentText()
        start = datetime.fromisoformat(f"{pickup_date}T{pickup_time}")
        end = datetime.fromisoformat(f"{dropoff_date}T{dropoff_time}")
        if end <= start:
            QMessageBox.warning(self, "Tarih Hatası", "İade tarihi alış tarihinden sonra olmalıdır.")
            return
        try:
            reservation_id = self.db.create_reservation(
                user_id=self.user["id"],
                car_id=self.car["id"],
                pickup_date=pickup_date,
                dropoff_date=dropoff_date,
                location=self.location.text(),
                extras_total=self.current_extras,
                total_amount=self.current_total,
                pickup_time=pickup_time,
                dropoff_time=dropoff_time,
            )
        except ValueError as exc:
            if str(exc) == "INVALID_DATE_RANGE":
                QMessageBox.warning(self, "Tarih Hatası", "İade tarihi alış tarihinden sonra olmalıdır.")
                return
            if str(exc) == "CAR_NOT_AVAILABLE":
                next_slot = self.db.next_available_slot(self.car["id"], start, end - start)
                QMessageBox.warning(
                    self,
                    "Araç Müsait Değil",
                    f"Bu araç seçtiğiniz aralıkta dolu. En erken {next_slot.strftime('%d.%m.%Y %H:%M')} itibarıyla müsait.",
                )
                return
            QMessageBox.warning(self, "Belge Doğrulaması", "Kiralama için TC kimlik ve ehliyet doğrulaması zorunludur.")
            return
        QMessageBox.information(self, "Rezervasyon Onaylandı", f"Rezervasyon #{reservation_id} başarıyla oluşturuldu.")
        self.accept()


class WebBookingDialog(QDialog):
    def __init__(self, parent: QWidget, db: DatabaseManager, user: dict, car: dict) -> None:
        super().__init__(parent)
        self.db = db
        self.user = user
        self.car = car
        self.step = 0
        self.setModal(True)
        self.setWindowFlags(Qt.Dialog | Qt.FramelessWindowHint)
        self.resize(1160, 740)
        self.setStyleSheet(APP_QSS)

        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        shell = QFrame()
        shell.setObjectName("BookingDialog")
        outer.addWidget(shell)

        root = QHBoxLayout(shell)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        summary = QFrame()
        summary.setObjectName("BookingSummary")
        summary.setFixedWidth(405)
        s_layout = QVBoxLayout(summary)
        s_layout.setContentsMargins(46, 36, 46, 36)
        s_layout.setSpacing(13)
        s_layout.addWidget(title_label("Rezervasyon Özeti", "SectionTitle"))
        img = CoverImageLabel(db.image_path(car["image_filename"]), 286)
        img.setFixedHeight(286)
        s_layout.addWidget(img)
        model = QLabel(car["model"])
        model.setStyleSheet("font-size: 29px; font-weight: 900;")
        s_layout.addWidget(model)
        brand = QLabel(car["brand"].upper())
        brand.setObjectName("BrandText")
        brand.setStyleSheet("font-size: 16px;")
        s_layout.addWidget(brand)
        s_layout.addStretch()
        self.base_label = self._summary_row(s_layout, "Günlük Ücret", money(car["daily_price"]))
        self.days_title_label = self._summary_row(s_layout, "Süre (1 Gün)", money(car["daily_price"]))
        self.extras_label = self._summary_row(s_layout, "Ek Hizmetler", money(0))
        self.discount_label = self._summary_row(s_layout, "Kampanya İndirimi", money(0))
        s_layout.addWidget(self._separator())
        self.total_label = self._summary_row(s_layout, "Toplam Tutar", money(car["daily_price"]), total=True)
        root.addWidget(summary)

        main = QFrame()
        main.setObjectName("BookingMain")
        m_layout = QVBoxLayout(main)
        m_layout.setContentsMargins(46, 34, 46, 30)
        m_layout.setSpacing(20)

        top = QHBoxLayout()
        self.step_labels: list[QLabel] = []
        for text in ("1. Tarih & Konum", "2. Ekstra", "3. Ödeme"):
            lbl = QLabel(text)
            lbl.setObjectName("StepTab")
            lbl.setFixedHeight(42)
            lbl.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
            self.step_labels.append(lbl)
            top.addWidget(lbl)
        top.addStretch()
        close_btn = QPushButton("×")
        close_btn.setObjectName("CloseRound")
        close_btn.setFixedSize(48, 48)
        close_btn.clicked.connect(self.reject)
        top.addWidget(close_btn)
        m_layout.addLayout(top)
        m_layout.addWidget(self._separator())

        self.pages = QStackedWidget()
        self.pages.setMinimumHeight(500)
        self.pages.setMaximumHeight(520)
        self.pages.addWidget(self._date_page_web())
        self.pages.addWidget(self._extras_page_web())
        self.pages.addWidget(self._payment_page_web())
        m_layout.addWidget(self.pages, 1)

        m_layout.addWidget(self._separator())
        footer = QHBoxLayout()
        self.prev_btn = QPushButton("Geri")
        self.prev_btn.setObjectName("Outline")
        self.prev_btn.setFixedHeight(50)
        self.prev_btn.clicked.connect(self.prev_step)
        self.next_btn = QPushButton("İleri →")
        self.next_btn.setObjectName("WhiteAction")
        self.next_btn.clicked.connect(self.next_step)
        self.submit_btn = QPushButton("Ödemeyi Tamamla ✓")
        self.submit_btn.setObjectName("PayAction")
        self.submit_btn.clicked.connect(self.submit)
        footer.addWidget(self.prev_btn)
        footer.addWidget(self.next_btn)
        footer.addWidget(self.submit_btn)
        footer.addStretch()
        m_layout.addLayout(footer)
        root.addWidget(main, 1)

        self.refresh_step()
        self.calculate()
        repolish_widget_tree(self)

    def _separator(self) -> QFrame:
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet(f"background: {BORDER_DIM}; max-height: 1px;")
        return line

    def _summary_row(self, parent: QVBoxLayout, label_text: str, value_text: str, total: bool = False) -> QLabel:
        row = QHBoxLayout()
        label = QLabel(label_text)
        label.setStyleSheet(f"color: {TEXT_MUTED}; font-size: {'20px' if total else '16px'}; font-weight: {'900' if total else '500'};")
        value = QLabel(value_text)
        value.setAlignment(Qt.AlignRight)
        value.setStyleSheet(f"font-size: {'24px' if total else '17px'}; font-weight: 900; color: #FFFFFF;")
        row.addWidget(label)
        row.addStretch()
        row.addWidget(value)
        parent.addLayout(row)
        return value

    def _date_page_web(self) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(0, 18, 0, 0)
        layout.setSpacing(22)
        layout.addWidget(title_label("Sürüşünüzü Planlayın", "SectionTitle"))
        layout.addWidget(self._field_label("ALIŞ & İADE LOKASYONU"))
        self.location = QComboBox()
        self.location.addItems(
            [
                "Sizcar Ana Merkez (Maslak)",
                "İstanbul Havalimanı VIP Teslim",
                "Zorlu Center Vale Noktası",
                "Galataport İstanbul",
                "Caddebostan Sahil Teslim",
            ]
        )
        layout.addWidget(self._input_wrap("⌖", self.location))
        row = QHBoxLayout()
        left = QVBoxLayout()
        right = QVBoxLayout()
        left.addWidget(self._field_label("ALIŞ TARİHİ"))
        right.addWidget(self._field_label("İADE TARİHİ"))
        self.pickup = DatePickerButton(QDate.currentDate())
        self.dropoff = DatePickerButton(QDate.currentDate().addDays(1))
        self.pickup_time = self._time_combo("10:00")
        self.dropoff_time = self._time_combo("10:00")
        self.pickup.dateChanged.connect(self.calculate)
        self.dropoff.dateChanged.connect(self.calculate)
        left.addWidget(self._input_wrap("▣", self.pickup))
        right.addWidget(self._input_wrap("▣", self.dropoff))
        row.addLayout(left)
        row.addSpacing(18)
        row.addLayout(right)
        left.addWidget(self._field_label("ALIŞ SAATİ"))
        left.addWidget(self._input_wrap("◷", self.pickup_time))
        right.addWidget(self._field_label("İADE SAATİ"))
        right.addWidget(self._input_wrap("◷", self.dropoff_time))
        layout.addLayout(row)
        layout.addStretch()
        return page

    def _extras_page_web(self) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(0, 18, 0, 0)
        layout.setSpacing(18)
        layout.addWidget(title_label("Premium Hizmetler", "SectionTitle"))
        self.extra_valet = self._premium_toggle(layout, "VIP Vale Teslimatı", "Aracınızı belirttiğiniz adrese biz getirelim.", "+₺1.500")
        self.extra_insurance = self._premium_toggle(layout, "Tam Kapsamlı Kasko", "Sıfır muafiyet, maksimum güvenlik.", "+₺2.000 /gün")
        self.extra_driver = self._premium_toggle(layout, "Ek Sürücü", "Yolculuk keyfini sevdiklerinizle paylaşın.", "+₺500 /gün")
        for chk in (self.extra_valet, self.extra_insurance, self.extra_driver):
            chk.toggled.connect(self.calculate)
        layout.addStretch()
        return page

    def _payment_page_web(self) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(0, 12, 0, 0)
        layout.setSpacing(10)
        layout.addWidget(title_label("Ödeme Bilgileri", "SectionTitle"))
        cc = QFrame()
        cc.setObjectName("CreditCard")
        cc.setFixedSize(365, 118)
        cc_layout = QVBoxLayout(cc)
        cc_layout.setContentsMargins(28, 20, 28, 18)
        number = QLabel("••••  ••••  ••••  ••••        ○○")
        number.setStyleSheet("font-size: 23px; letter-spacing: 3px; font-weight: 900;")
        cc_layout.addWidget(number)
        cc_layout.addStretch()
        bottom = QHBoxLayout()
        bottom.addWidget(muted_label("KART SAHİBİ", False))
        bottom.addStretch()
        bottom.addWidget(muted_label("AA/YY", False))
        cc_layout.addLayout(bottom)
        layout.addWidget(cc)
        self.cc_name = QLineEdit()
        self.cc_name.setPlaceholderText("AD SOYAD")
        self.cc_number = QLineEdit()
        self.cc_number.setPlaceholderText("0000 0000 0000 0000")
        self.cc_exp = QLineEdit()
        self.cc_exp.setPlaceholderText("AA/YY")
        self.cc_cvv = QLineEdit()
        self.cc_cvv.setPlaceholderText("***")
        self.cc_cvv.setEchoMode(QLineEdit.Password)
        layout.addWidget(self._field_label("KART ÜZERİNDEKİ İSİM"))
        layout.addWidget(self._input_wrap("♙", self.cc_name))
        layout.addWidget(self._field_label("KART NUMARASI"))
        layout.addWidget(self._input_wrap("▭", self.cc_number))
        row = QHBoxLayout()
        exp = QVBoxLayout()
        cvv = QVBoxLayout()
        exp.addWidget(self._field_label("SON KULLANMA"))
        cvv.addWidget(self._field_label("CVV"))
        exp.addWidget(self._input_wrap("▣", self.cc_exp))
        cvv.addWidget(self._input_wrap("▣", self.cc_cvv))
        row.addLayout(exp)
        row.addSpacing(18)
        row.addLayout(cvv)
        layout.addLayout(row)
        layout.addStretch()
        return page

    def _time_combo(self, default: str = "10:00") -> QComboBox:
        combo = QComboBox()
        combo.addItems(BOOKING_TIME_OPTIONS)
        combo.setCurrentText(default if default in BOOKING_TIME_OPTIONS else BOOKING_TIME_OPTIONS[0])
        combo.currentTextChanged.connect(self.calculate)
        return combo

    def _field_label(self, text: str) -> QLabel:
        label = QLabel(text)
        label.setStyleSheet(f"color: {TEXT_MUTED}; font-size: 13px; font-weight: 800; letter-spacing: 1px;")
        return label

    def _input_wrap(self, icon_text: str, widget: QWidget) -> QFrame:
        frame = QFrame()
        frame.setObjectName("BookingInput")
        frame.setFixedHeight(56)
        layout = QHBoxLayout(frame)
        layout.setContentsMargins(20, 0, 16, 0)
        icon = QLabel(icon_text)
        icon.setStyleSheet(f"color: {ACCENT}; font-size: 23px; font-weight: 900;")
        icon.setFixedWidth(28)
        layout.addWidget(icon)
        widget.setStyleSheet("background: transparent; border: none; font-size: 18px; font-weight: 700;")
        layout.addWidget(widget, 1)
        return frame

    def _premium_toggle(self, parent: QVBoxLayout, title: str, desc: str, price: str) -> QPushButton:
        btn = QPushButton()
        btn.setObjectName("PremiumCard")
        btn.setCheckable(True)
        btn.setFixedHeight(92)
        btn.setCursor(Qt.PointingHandCursor)
        
        layout = QHBoxLayout(btn)
        layout.setContentsMargins(24, 14, 24, 14)
        
        text_col = QVBoxLayout()
        title_label_widget = QLabel(title)
        title_label_widget.setStyleSheet("font-size: 17px; font-weight: 900; background: transparent;")
        title_label_widget.setAttribute(Qt.WA_TransparentForMouseEvents)
        text_col.addWidget(title_label_widget)
        
        desc_label = muted_label(desc, False)
        desc_label.setStyleSheet(f"color: {TEXT_MUTED}; background: transparent;")
        desc_label.setAttribute(Qt.WA_TransparentForMouseEvents)
        text_col.addWidget(desc_label)
        layout.addLayout(text_col, 1)
        
        price_label = QLabel(price)
        price_label.setStyleSheet(f"color: {ACCENT}; font-size: 16px; font-weight: 900; background: transparent;")
        price_label.setAttribute(Qt.WA_TransparentForMouseEvents)
        layout.addWidget(price_label)
        
        check_indicator = QLabel()
        check_indicator.setFixedSize(28, 28)
        check_indicator.setStyleSheet("border-radius: 14px; border: 2px solid rgba(255,255,255,30); background: transparent;")
        check_indicator.setAttribute(Qt.WA_TransparentForMouseEvents)
        layout.addSpacing(12)
        layout.addWidget(check_indicator)
        
        def on_toggle(checked: bool):
            if checked:
                check_indicator.setStyleSheet(f"border-radius: 14px; border: 2px solid {ACCENT}; background: {ACCENT}; color: #000; font-weight: 900; font-size: 16px;")
                check_indicator.setText("✓")
                check_indicator.setAlignment(Qt.AlignCenter)
            else:
                check_indicator.setStyleSheet("border-radius: 14px; border: 2px solid rgba(255,255,255,30); background: transparent;")
                check_indicator.setText("")
                
        btn.toggled.connect(on_toggle)
        parent.addWidget(btn)
        return btn

    def calculate(self) -> None:
        try:
            days = self.db.rental_days_for_interval(
                self.pickup.date().toString("yyyy-MM-dd"),
                self.pickup_time.currentText(),
                self.dropoff.date().toString("yyyy-MM-dd"),
                self.dropoff_time.currentText(),
            )
        except ValueError:
            days = 1
        daily_total = self.car["daily_price"] * days
        extras = 0
        if getattr(self, "extra_valet", None) and self.extra_valet.isChecked():
            extras += 1500
        if getattr(self, "extra_insurance", None) and self.extra_insurance.isChecked():
            extras += 2000 * days
        if getattr(self, "extra_driver", None) and self.extra_driver.isChecked():
            extras += 500 * days
        quote = self.db.calculate_booking_total(self.user["id"], self.car["id"], days, extras)
        self.days_title_label.setText(money(daily_total))
        self.extras_label.setText(money(extras))
        discount_text = money(0)
        if quote["discount_amount"]:
            discount_text = f"-{money(quote['discount_amount'])}"
        if quote["campaign_title"] and quote["discount_percent"]:
            discount_text += f"  (%{quote['discount_percent']})"
        self.discount_label.setText(discount_text)
        self.total_label.setText(money(quote["total"]))
        self.current_extras = extras
        self.current_discount = quote["discount_amount"]
        self.current_campaign_id = quote["campaign_id"]
        self.current_total = quote["total"]

    def refresh_step(self) -> None:
        self.pages.setCurrentIndex(self.step)
        self.prev_btn.setVisible(self.step > 0)
        self.next_btn.setVisible(self.step < 2)
        self.submit_btn.setVisible(self.step == 2)
        for index, label in enumerate(self.step_labels):
            label.setObjectName("StepTabActive" if index == self.step else "StepTab")
            label.style().unpolish(label)
            label.style().polish(label)

    def next_step(self) -> None:
        self.step = min(2, self.step + 1)
        self.refresh_step()

    def prev_step(self) -> None:
        self.step = max(0, self.step - 1)
        self.refresh_step()

    def submit(self) -> None:
        pickup_date = self.pickup.date().toString("yyyy-MM-dd")
        dropoff_date = self.dropoff.date().toString("yyyy-MM-dd")
        pickup_time = self.pickup_time.currentText()
        dropoff_time = self.dropoff_time.currentText()
        start = datetime.fromisoformat(f"{pickup_date}T{pickup_time}")
        end = datetime.fromisoformat(f"{dropoff_date}T{dropoff_time}")
        if end <= start:
            QMessageBox.warning(self, "Tarih Hatası", "İade tarihi alış tarihinden sonra olmalıdır.")
            return
        try:
            reservation_id = self.db.create_reservation(
                user_id=self.user["id"],
                car_id=self.car["id"],
                pickup_date=pickup_date,
                dropoff_date=dropoff_date,
                location=self.location.currentText(),
                extras_total=self.current_extras,
                discount_amount=self.current_discount,
                campaign_id=self.current_campaign_id,
                total_amount=self.current_total,
                pickup_time=pickup_time,
                dropoff_time=dropoff_time,
            )
        except ValueError as exc:
            if str(exc) == "INVALID_DATE_RANGE":
                QMessageBox.warning(self, "Tarih Hatası", "İade tarihi alış tarihinden sonra olmalıdır.")
                return
            if str(exc) == "CAR_NOT_AVAILABLE":
                next_slot = self.db.next_available_slot(self.car["id"], start, end - start)
                QMessageBox.warning(
                    self,
                    "Araç Müsait Değil",
                    f"Bu araç seçtiğiniz aralıkta dolu. En erken {next_slot.strftime('%d.%m.%Y %H:%M')} itibarıyla müsait.",
                )
                return
            QMessageBox.warning(self, "Belge Doğrulaması", "Kiralama için TC kimlik ve ehliyet doğrulaması zorunludur.")
            return
        QMessageBox.information(self, "Rezervasyon Onaylandı", f"Rezervasyon #{reservation_id} başarıyla oluşturuldu.")
        self.accept()


class GodModeHudPanel(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedWidth(650)
        self.offset = 0.0
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_glow)
        self.timer.start(30)

    def update_glow(self):
        self.offset += 0.05
        if self.offset > math.pi * 2:
            self.offset = 0.0
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        w = self.width()
        h = self.height()
        
        path = QPainterPath()
        path.moveTo(40, 0)
        path.lineTo(w, 0)
        path.lineTo(w, h - 40)
        path.lineTo(w - 40, h)
        path.lineTo(0, h)
        path.lineTo(0, 40)
        path.closeSubpath()
        
        painter.fillPath(path, QColor(0, 0, 0, 180))
        
        pen = QPen()
        pen.setWidth(2)
        grad = QLinearGradient(0, 0, w, h)
        c1 = abs(math.sin(self.offset))
        c2 = abs(math.cos(self.offset))
        
        grad.setColorAt(0.0, QColor(226, 185, 97, int(c1 * 255)))
        grad.setColorAt(0.5, QColor(0, 255, 255, int(c2 * 150)))
        grad.setColorAt(1.0, QColor(226, 185, 97, int((1 - c1) * 255)))
        
        pen.setBrush(grad)
        painter.setPen(pen)
        painter.drawPath(path)


class GodModeInput(QLineEdit):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.anim_val = 0.0
        self.anim_timer = QTimer(self)
        self.anim_timer.timeout.connect(self.update_anim)
        self.setStyleSheet("background: transparent; color: #FFFFFF; font-size: 17px; font-weight: 500; padding: 14px 4px; border: none;")

    def update_anim(self):
        if self.hasFocus():
            self.anim_val += 0.02
            if self.anim_val > 1.0:
                self.anim_val = 0.0
        else:
            self.anim_val = 0.0
        self.update()

    def focusInEvent(self, event):
        super().focusInEvent(event)
        self.anim_timer.start(16)

    def focusOutEvent(self, event):
        super().focusOutEvent(event)
        self.anim_timer.stop()
        self.anim_val = 0.0
        self.update()

    def paintEvent(self, event):
        super().paintEvent(event)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        w = self.width()
        h = self.height()
        painter.fillRect(0, h - 2, w, 2, QColor(255, 255, 255, 20))
        if self.hasFocus():
            grad = QLinearGradient(0, 0, w, 0)
            grad.setColorAt(0.0, QColor(226, 185, 97, 0))
            if 0.0 <= self.anim_val <= 1.0:
                grad.setColorAt(self.anim_val, QColor(226, 185, 97, 255))
            grad.setColorAt(1.0, QColor(226, 185, 97, 0))
            painter.fillRect(0, h - 2, w, 2, grad)


class GodModeButton(QPushButton):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.anim_val = 0.0
        self.anim_timer = QTimer(self)
        self.anim_timer.timeout.connect(self.update_anim)
        self.setStyleSheet("background: transparent; color: #E2B961; font-size: 15px; font-weight: 800; letter-spacing: 4px; padding: 18px; border: none;")

    def enterEvent(self, event):
        super().enterEvent(event)
        self.anim_timer.start(16)

    def leaveEvent(self, event):
        super().leaveEvent(event)
        self.anim_timer.stop()
        self.anim_val = 0.0
        self.update()

    def update_anim(self):
        self.anim_val += 0.03
        if self.anim_val > 1.0:
            self.anim_val = 0.0
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        w = self.width()
        h = self.height()
        painter.setPen(QPen(QColor(226, 185, 97, 70), 1))
        painter.drawRect(0, 0, w - 1, h - 1)
        if self.underMouse():
            grad = QLinearGradient(0, 0, w, 0)
            grad.setColorAt(0.0, QColor(226, 185, 97, 0))
            if 0.0 <= self.anim_val <= 1.0:
                grad.setColorAt(self.anim_val, QColor(226, 185, 97, 80))
            grad.setColorAt(1.0, QColor(226, 185, 97, 0))
            painter.fillRect(1, 1, w - 2, h - 2, grad)
        super().paintEvent(event)


class AuthScreen(QWidget):
    def __init__(self, db: DatabaseManager, on_login: Callable[[dict], None], assets_dir: Path) -> None:
        super().__init__()
        self.db = db
        self.on_login = on_login
        self.assets_dir = assets_dir
        self.setObjectName("Root")

        self.main_layout = QHBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        self.main_layout.addStretch()

        self.hud_panel = GodModeHudPanel()
        right_layout = QVBoxLayout(self.hud_panel)
        right_layout.setContentsMargins(80, 80, 80, 80)
        right_layout.setAlignment(Qt.AlignCenter)

        logo = QLabel("S İ Z C A R")
        logo.setStyleSheet("font-size: 38px; font-weight: 300; letter-spacing: 16px; color: #FFFFFF; background: transparent;")
        logo.setAlignment(Qt.AlignCenter)
        right_layout.addWidget(logo)

        welcome_label = QLabel("HOŞGELDİNİZ")
        welcome_label.setStyleSheet("font-size: 11px; font-weight: 900; color: #00FFFF; letter-spacing: 8px; background: transparent;")
        welcome_label.setAlignment(Qt.AlignCenter)
        right_layout.addWidget(welcome_label)
        right_layout.addSpacing(60)

        tabs = QHBoxLayout()
        self.login_tab = QPushButton("SİSTEME GİR")
        self.register_tab = QPushButton("YENİ BAĞLANTI")
        for btn in (self.login_tab, self.register_tab):
            btn.setCheckable(True)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setStyleSheet("background: transparent; color: rgba(255,255,255,80); font-weight: 900; letter-spacing: 2px; border: none; font-size: 14px;")
            tabs.addWidget(btn)
        self.login_tab.setChecked(True)
        self.login_tab.setStyleSheet("background: transparent; color: #E2B961; font-weight: 900; letter-spacing: 2px; border: none; font-size: 14px;")
        
        def sync_styles(idx: int):
            self.login_tab.setStyleSheet("background: transparent; color: " + ("#E2B961" if idx == 0 else "rgba(255,255,255,80)") + "; font-weight: 900; letter-spacing: 2px; border: none; font-size: 14px;")
            self.register_tab.setStyleSheet("background: transparent; color: " + ("#E2B961" if idx == 1 else "rgba(255,255,255,80)") + "; font-weight: 900; letter-spacing: 2px; border: none; font-size: 14px;")
            self.stack.setCurrentIndex(idx)
            
        self.login_tab.clicked.connect(lambda: sync_styles(0))
        self.register_tab.clicked.connect(lambda: sync_styles(1))
        right_layout.addLayout(tabs)
        right_layout.addSpacing(20)

        self.stack = QStackedWidget()
        self.stack.setStyleSheet("background: transparent;")
        self.stack.addWidget(self._login_form())
        self.stack.addWidget(self._register_form())
        right_layout.addWidget(self.stack)

        right_layout.addSpacing(60)
        footer = QLabel("VFX OVERRIDE ACTIVE")
        footer.setStyleSheet("font-size: 9px; font-weight: 900; color: rgba(0,255,255,50); letter-spacing: 4px; background: transparent;")
        footer.setAlignment(Qt.AlignCenter)
        right_layout.addWidget(footer)

        self.main_layout.addWidget(self.hud_panel)

        self.offset = 0.0
        self.particles = [[random.randint(0, 2560), random.randint(0, 1440), random.uniform(0.5, 2.0), random.uniform(0, math.pi*2)] for _ in range(120)]
        self.pixmap = QPixmap("C:/Users/eserc/.gemini/antigravity/brain/24f181a9-0354-445f-9670-2c89a83b854e/ultra_minimalist_car_1778085313176.png")
        if self.pixmap.isNull():
            self.pixmap = QPixmap(str(assets_dir / "luxury_electric_car_1777911152636.png"))
            
        self.vfx_timer = QTimer(self)
        self.vfx_timer.timeout.connect(self.update_vfx)
        self.vfx_timer.start(16)
        repolish_widget_tree(self)

    def update_vfx(self):
        self.offset += 1.0
        for p in self.particles:
            p[1] -= p[2]
            p[3] += 0.05
            if p[1] < 0:
                p[1] = self.height() + 10
                p[0] = random.randint(0, self.width())
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setRenderHint(QPainter.SmoothPixmapTransform)
        
        painter.fillRect(self.rect(), QColor(5, 5, 8))
        
        if not self.pixmap.isNull():
            img_h = self.height()
            img_w = int((self.pixmap.width() / self.pixmap.height()) * img_h)
            painter.drawPixmap(0, 0, img_w, img_h, self.pixmap)
            
        fade = QLinearGradient(0, 0, self.width(), 0)
        fade.setColorAt(0.0, QColor(5, 5, 8, 40))
        fade.setColorAt(0.5, QColor(5, 5, 8, 200))
        fade.setColorAt(0.8, QColor(5, 5, 8, 255))
        fade.setColorAt(1.0, QColor(5, 5, 8, 255))
        painter.fillRect(self.rect(), fade)

        painter.setPen(Qt.NoPen)
        for p in self.particles:
            alpha = int(abs(math.sin(p[3])) * 150 + 50)
            painter.setBrush(QColor(226, 185, 97, alpha))
            painter.drawEllipse(int(p[0]), int(p[1]), int(p[2]*1.5), int(p[2]*1.5))

    def _login_form(self) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(32)
        
        role_layout = QHBoxLayout()
        role_layout.setSpacing(16)
        self.btn_customer = GodModeButton("MÜŞTERİ")
        self.btn_admin = GodModeButton("ADMİN")
        
        self.role_group = QButtonGroup(page)
        self.role_group.setExclusive(True)
        
        for btn in (self.btn_customer, self.btn_admin):
            btn.setCheckable(True)
            btn.setCursor(Qt.PointingHandCursor)
            self.role_group.addButton(btn)
            role_layout.addWidget(btn)
            
        self.btn_customer.setChecked(True)
        
        self.email = GodModeInput()
        self.email.setPlaceholderText("E-POSTA KİMLİĞİ")
        
        self.password = GodModeInput()
        self.password.setPlaceholderText("ŞİFRELEME ANAHTARI")
        self.password.setEchoMode(QLineEdit.Password)

        def update_credentials() -> None:
            if self.btn_customer.isChecked():
                self.email.setText(DatabaseManager.DEMO_CUSTOMER_EMAIL)
                self.password.setText("Demo1234")
            else:
                self.email.setText("admin@sizcar.local")
                self.password.setText("Admin123")

        self.btn_customer.toggled.connect(update_credentials)
        update_credentials()
        
        layout.addLayout(role_layout)
        layout.addWidget(self.email)
        layout.addWidget(self.password)
        layout.addSpacing(10)
        
        btn = GodModeButton("SİSTEME GİRİŞ YAP")
        btn.setCursor(Qt.PointingHandCursor)
        btn.clicked.connect(self.login)
        layout.addWidget(btn)
        return page

    def _register_form(self) -> QWidget:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(32)
        
        self.reg_name = GodModeInput()
        self.reg_name.setPlaceholderText("AD SOYAD")
        
        self.reg_email = GodModeInput()
        self.reg_email.setPlaceholderText("E-POSTA KİMLİĞİ")
        
        self.reg_password = GodModeInput()
        self.reg_password.setPlaceholderText("ŞİFRELEME ANAHTARI")
        self.reg_password.setEchoMode(QLineEdit.Password)
        
        layout.addWidget(self.reg_name)
        layout.addWidget(self.reg_email)
        layout.addWidget(self.reg_password)
        layout.addSpacing(10)
        
        btn = GodModeButton("KAYIT OLUŞTUR")
        btn.setCursor(Qt.PointingHandCursor)
        btn.clicked.connect(self.register)
        layout.addWidget(btn)
        return page

    def login(self) -> None:
        role = "customer" if self.btn_customer.isChecked() else "admin"
        user = self.db.authenticate_credentials(self.email.text(), self.password.text())
        if not user:
            QMessageBox.warning(self, "Erişim Reddedildi", "Bilgileriniz doğrulanamadı. Lütfen tekrar deneyin.")
            return
        if role == "admin" and user["role"] != "admin":
            QMessageBox.warning(self, "Yetki Gerekli", "Bu hesap admin paneline erişemez.")
            return
        if role != "admin" and user["role"] == "admin":
            self.btn_admin.setChecked(True)
        self.on_login(user)

    def register(self) -> None:
        user_id = self.db.register_user(self.reg_name.text(), self.reg_email.text(), self.reg_password.text())
        if user_id is None:
            QMessageBox.warning(self, "Kayıt Başarısız", "Şifre en az 8 karakter olmalı veya e-posta kullanımda.")
            return
        user = self.db.get_user(user_id)
        QMessageBox.information(self, "Hoş Geldiniz", "Hesabınız oluşturuldu.")
        self.on_login(user)


class CustomerApp(QWidget):
    def __init__(self, db: DatabaseManager, user: dict, assets_dir: Path, logout: Callable[[], None]) -> None:
        super().__init__()
        self.setObjectName("Root")
        self.db = db
        self.user = user
        self.assets_dir = assets_dir
        self.logout = logout
        self.current_page = "home"
        self.home_page = 0
        self.home_columns = 3
        self.home_carousel_animating = False
        self.modal_flow_open = False
        self.nav_buttons: dict[str, QPushButton] = {}

        root = QHBoxLayout(self)
        root.setContentsMargins(16, 16, 16, 16)
        root.setSpacing(16)
        root.addWidget(self._sidebar(), 0)
        root.addWidget(self._workspace(), 1)
        self.switch_page("home")

        self.carousel_timer = QTimer(self)
        self.carousel_timer.timeout.connect(self._rotate_home_cards)
        self.carousel_timer.start(7000)

        self.live_refresh_timer = QTimer(self)
        self.live_refresh_timer.timeout.connect(self._live_refresh_current_page)
        self.live_refresh_timer.start(5000)
        repolish_widget_tree(self)

        QTimer.singleShot(600, lambda: self.toast("Başarılı", "SIZCAR sistemine giriş yapıldı."))

    def resizeEvent(self, event) -> None:  # noqa: N802 - Qt naming
        super().resizeEvent(event)
        if self.current_page == "home" and hasattr(self, "home_grid"):
            columns = self._home_column_count()
            if columns != self.home_columns:
                self.home_columns = columns
                self._populate_home_grid()

    def showEvent(self, event) -> None:  # noqa: N802 - Qt naming
        super().showEvent(event)
        if self.current_page == "home" and hasattr(self, "home_grid"):
            self._populate_home_grid()

    def _live_refresh_current_page(self) -> None:
        if self.modal_flow_open:
            return
        if self.current_page == "campaigns":
            self.reload_campaigns()
        elif self.current_page == "rentals":
            self.reload_reservations()

    def _user_avatar_filename(self) -> str:
        filename = str(self.user.get("avatar_filename") or "").strip()
        return filename or DatabaseManager.DEFAULT_AVATAR_FILENAME

    def _user_avatar_path(self) -> Path:
        return self.assets_dir / self._user_avatar_filename()

    def _copy_profile_avatar(self, source: Path) -> str:
        source = Path(source)
        if not source.exists() or not source.is_file():
            raise ValueError("Seçilen profil fotoğrafı bulunamadı.")
        suffix = source.suffix.lower() or ".png"
        if suffix not in {".png", ".jpg", ".jpeg", ".webp", ".bmp"}:
            raise ValueError("Lütfen PNG, JPG, WEBP veya BMP formatında bir görsel seçin.")
        if QPixmap(str(source)).isNull():
            raise ValueError("Bu dosya okunabilir bir görsel değil.")

        uploads = self.assets_dir / "uploads"
        uploads.mkdir(parents=True, exist_ok=True)
        stem = "".join(ch.lower() if ch.isascii() and ch.isalnum() else "-" for ch in source.stem)
        stem = stem.strip("-") or "profil"
        filename = f"{datetime.now().strftime('%Y%m%d%H%M%S')}-avatar-{self.user['id']}-{stem}{suffix}"
        destination = uploads / filename
        shutil.copy2(source, destination)
        return f"uploads/{filename}"

    def _refresh_profile_avatar_widgets(self) -> None:
        avatar_path = self._user_avatar_path()
        for attr_name in ("profile_avatar", "sidebar_avatar"):
            avatar = getattr(self, attr_name, None)
            if isinstance(avatar, RoundImageLabel):
                avatar.set_image(avatar_path)

    def _set_profile_avatar_from_path(self, source: Path) -> str:
        avatar_filename = self._copy_profile_avatar(source)
        self.db.update_user_avatar(self.user["id"], avatar_filename)
        refreshed_user = self.db.get_user(self.user["id"])
        if refreshed_user:
            self.user = refreshed_user
        self._refresh_profile_avatar_widgets()
        return avatar_filename

    def change_profile_avatar(self) -> None:
        path, _ = QFileDialog.getOpenFileName(
            self,
            "Profil Fotoğrafı Seç",
            str(Path.home()),
            "Görseller (*.png *.jpg *.jpeg *.webp *.bmp)",
        )
        if not path:
            return
        try:
            self._set_profile_avatar_from_path(Path(path))
        except (OSError, ValueError) as exc:
            self.toast("Profil Fotoğrafı", str(exc))
            return
        self.toast("Profil Fotoğrafı", "Yeni fotoğrafınız anında güncellendi.")

    def _sidebar(self) -> QWidget:
        side = card_frame("Sidebar")
        side.setFixedWidth(300)
        layout = QVBoxLayout(side)
        layout.setContentsMargins(24, 28, 24, 28)
        layout.setSpacing(10)
        brand_row = QHBoxLayout()
        icon = QFrame()
        icon.setObjectName("IconBox")
        icon.setFixedSize(42, 42)
        icon_layout = QVBoxLayout(icon)
        icon_layout.setContentsMargins(0, 0, 0, 0)
        icon_label = QLabel("≡")
        icon_label.setAlignment(Qt.AlignCenter)
        icon_label.setStyleSheet(f"color: {ACCENT}; font-size: 26px; font-weight: 900;")
        icon_layout.addWidget(icon_label)
        brand = QLabel("SIZCAR")
        brand.setObjectName("Brand")
        brand_row.addWidget(icon)
        brand_row.addWidget(brand)
        brand_row.addStretch()
        layout.addLayout(brand_row)
        layout.addSpacing(38)
        layout.addWidget(muted_label("ANA MENÜ", True))
        for key, text in [("home", "Kokpit"), ("browse", "Filo & Rezervasyon"), ("rentals", "Sürüşlerim")]:
            layout.addWidget(self._nav_btn(key, text))
        layout.addSpacing(180)
        layout.addWidget(muted_label("KİŞİSEL", True))
        for key, text in [("campaigns", "Ayrıcalıklar"), ("profile", "Profil & Ayarlar"), ("support", "Concierge Desteği")]:
            layout.addWidget(self._nav_btn(key, text))
        layout.addStretch()
        mini = card_frame("UserMini")
        mini_layout = QHBoxLayout(mini)
        mini_layout.setContentsMargins(12, 12, 12, 12)
        self.sidebar_avatar = RoundImageLabel(self._user_avatar_path(), 48)
        mini_layout.addWidget(self.sidebar_avatar)
        user_text = QVBoxLayout()
        user_text.addWidget(QLabel(self.user["full_name"]))
        user_text.addWidget(muted_label(pretty(self.user["member_status"]), True))
        mini_layout.addLayout(user_text)
        out = QPushButton("↪")
        out.setToolTip("Çıkış Yap")
        out.clicked.connect(self.logout)
        mini_layout.addWidget(out)
        layout.addWidget(mini)
        return side

    def _nav_btn(self, key: str, text: str) -> QPushButton:
        prefixes = {
            "home": "◉  ",
            "browse": "▱  ",
            "rentals": "◌  ",
            "campaigns": "◇  ",
            "profile": "⚙  ",
            "support": "☏  ",
        }
        btn = QPushButton(prefixes.get(key, "") + text)
        btn.setObjectName("Nav")
        btn.setCheckable(True)
        btn.setFixedHeight(56)
        btn.clicked.connect(lambda: self.switch_page(key))
        self.nav_buttons[key] = btn
        return btn

    def _workspace(self) -> QWidget:
        workspace = card_frame("Workspace")
        layout = QVBoxLayout(workspace)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        layout.addWidget(self._topbar())
        self.stack = QStackedWidget()
        self.pages = {
            "home": self._home_view(),
            "browse": self._browse_view(),
            "rentals": self._rentals_view(),
            "campaigns": self._campaigns_view(),
            "profile": self._profile_view(),
            "support": self._support_view(),
        }
        for page in self.pages.values():
            self.stack.addWidget(page)
        layout.addWidget(self.stack, 1)
        return workspace

    def _topbar(self) -> QWidget:
        bar = QFrame()
        bar.setObjectName("Topbar")
        bar.setFixedHeight(92)
        layout = QHBoxLayout(bar)
        layout.setContentsMargins(32, 20, 32, 20)
        layout.setSpacing(24)
        search_box = QFrame()
        search_box.setObjectName("SearchBox")
        search_box.setFixedSize(368, 50)
        search_layout = QHBoxLayout(search_box)
        search_layout.setContentsMargins(16, 0, 16, 0)
        search_icon = QLabel("⌕")
        search_icon.setStyleSheet(f"color: {TEXT_MUTED}; font-size: 24px;")
        search_layout.addWidget(search_icon)
        self.global_search = QLineEdit()
        self.global_search.setPlaceholderText("Araç, kategori veya plaka arayın...")
        self.global_search.setStyleSheet("background: transparent; border: none; padding: 0;")
        self.global_search.returnPressed.connect(lambda: self.switch_page("browse"))
        self.global_search.textChanged.connect(
            lambda: self.reload_browse() if self.current_page == "browse" and hasattr(self, "browse_grid") else None
        )
        search_layout.addWidget(self.global_search, 1)
        layout.addWidget(search_box)
        layout.addStretch()
        self.clock = QLabel()
        self.clock.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        layout.addWidget(self.clock)
        timer = QTimer(self)
        timer.timeout.connect(self._tick)
        timer.start(1000)
        self._tick()
        self.notif_btn = QPushButton("◔")
        self.notif_btn.setObjectName("NotificationButton")
        self.notif_btn.setFixedSize(46, 46)
        self.notif_btn.clicked.connect(self.show_notifications)
        self.notification_dot = QLabel("●", self.notif_btn)
        self.notification_dot.setStyleSheet(f"color: {ACCENT}; background: transparent; font-size: 16px;")
        self.notification_dot.setFixedSize(14, 14)
        self.notification_dot.move(28, 7)
        self.notification_dot.setAttribute(Qt.WA_TransparentForMouseEvents)
        settings = QPushButton("⚙")
        settings.setFixedSize(46, 46)
        settings.clicked.connect(lambda: self.switch_page("profile"))
        layout.addWidget(self.notif_btn)
        layout.addWidget(settings)
        self.update_notification_indicator()
        return bar

    def _page_shell(self) -> tuple[QScrollArea, QVBoxLayout]:
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setContentsMargins(36, 36, 36, 36)
        layout.setSpacing(32)
        scroll.setWidget(content)
        return scroll, layout

    def _home_view(self) -> QWidget:
        scroll, layout = self._page_shell()
        hero = HeroFrame(self.assets_dir / "luxury_sports_car_1777911121566.png")
        hero_layout = QVBoxLayout(hero)
        hero_layout.setContentsMargins(32, 100, 32, 40)
        hero_layout.setSpacing(14)
        hero_layout.addStretch(3)
        label = QLabel("SIZCAR EXCLUSIVE")
        label.setObjectName("HeroLabel")
        label.setAlignment(Qt.AlignCenter)
        label.setStyleSheet(f"color: {ACCENT}; font-size: 11px; font-weight: 900; letter-spacing: 3px; background: transparent;")
        hero_layout.addWidget(label, alignment=Qt.AlignCenter)
        title = title_label("Sıra Dışı Bir<br>Deneyim.", "HeroTitle")
        title.setAlignment(Qt.AlignCenter)
        title.setMaximumWidth(720)
        title.setStyleSheet("color: #FFFFFF; font-size: 64px; font-weight: 900; background: transparent;")
        hero_layout.addWidget(title, alignment=Qt.AlignCenter)
        subtitle = QLabel("Dünyanın en prestijli araçlarından oluşan özel koleksiyonumuzu keşfedin.")
        subtitle.setObjectName("HeroSubtitle")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setWordWrap(True)
        subtitle.setMaximumWidth(700)
        subtitle.setStyleSheet("color: rgba(255,255,255,165); font-size: 16px; font-weight: 600; background: transparent;")
        hero_layout.addWidget(subtitle, alignment=Qt.AlignCenter)
        hero_layout.addSpacing(82)
        booking = card_frame("BookingBar")
        booking.setFixedHeight(76)
        booking.setMinimumWidth(700)
        booking.setMaximumWidth(780)
        booking.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        booking_layout = QHBoxLayout(booking)
        booking_layout.setContentsMargins(34, 8, 8, 8)
        booking_layout.setSpacing(24)
        self.home_location = QComboBox()
        self.home_location.addItems(["İstanbul, Türkiye", "Maslak, İstanbul", "İstanbul Havalimanı", "Galataport İstanbul"])
        self.home_pickup = DateTimePickerButton(QDate(2026, 5, 10), QTime(10, 0))
        self.home_dropoff = DateTimePickerButton(QDate(2026, 5, 15), QTime(10, 0))
        booking_layout.addWidget(self._booking_field("LOKASYON", self.home_location), 1)
        booking_layout.addWidget(self._bar_divider())
        booking_layout.addWidget(self._booking_field("ALIŞ TARİHİ", self.home_pickup), 1)
        booking_layout.addWidget(self._bar_divider())
        booking_layout.addWidget(self._booking_field("İADE TARİHİ", self.home_dropoff), 1)
        search = QPushButton("⌕")
        search.setObjectName("RoundSearch")
        search.setFixedSize(58, 58)
        search.clicked.connect(lambda: self.switch_page("browse"))
        booking_layout.addWidget(search)
        hero_layout.addWidget(booking, alignment=Qt.AlignCenter)
        hero_layout.addStretch(1)
        layout.addWidget(hero)
        layout.addSpacing(16)

        header = QHBoxLayout()
        header.addWidget(title_label("Filomuz"))
        all_btn = QPushButton("Tüm Modelleri Gör  →")
        all_btn.setObjectName("ProLink")
        all_btn.clicked.connect(lambda: self.switch_page("browse"))
        header.addStretch()
        header.addWidget(all_btn)
        layout.addLayout(header)
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet(f"background: {BORDER_DIM}; max-height: 1px;")
        layout.addWidget(line)
        self.home_grid_widget = QWidget()
        self.home_grid = QGridLayout(self.home_grid_widget)
        self.home_grid.setContentsMargins(0, 4, 0, 0)
        self.home_grid.setSpacing(28)
        layout.addWidget(self.home_grid_widget)
        self._populate_home_grid()
        return scroll

    def _booking_field(self, label: str, widget: QWidget) -> QWidget:
        field = QFrame()
        field.setObjectName("BookingField")
        layout = QVBoxLayout(field)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(4)
        lbl = QLabel(label)
        lbl.setObjectName("FieldLabel")
        layout.addWidget(lbl)
        layout.addWidget(widget)
        return field

    def _bar_divider(self) -> QFrame:
        line = QFrame()
        line.setFrameShape(QFrame.VLine)
        line.setFixedWidth(1)
        line.setStyleSheet("background: rgba(255, 255, 255, 26); margin-top: 14px; margin-bottom: 14px;")
        return line

    def _browse_view(self) -> QWidget:
        page = QWidget()
        root = QHBoxLayout(page)
        root.setContentsMargins(36, 36, 36, 36)
        root.setSpacing(28)
        filters = card_frame("FleetFilter")
        filters.setFixedWidth(320)
        f_layout = QVBoxLayout(filters)
        f_layout.setContentsMargins(28, 28, 28, 28)
        f_layout.setSpacing(14)
        f_layout.addWidget(title_label("Filtreler", "SectionTitle"))
        cat = muted_label("KATEGORİ", True)
        cat.setStyleSheet("font-size: 13px; font-weight: 900; letter-spacing: 1px;")
        f_layout.addWidget(cat)
        self.filter_all = QCheckBox("Tüm Araçlar")
        self.filter_all.setChecked(True)
        self.filter_sport = QCheckBox("Super Sport")
        self.filter_suv = QCheckBox("Lüks SUV")
        self.filter_sedan = QCheckBox("Executive Sedan")
        self.category_checks = [self.filter_sport, self.filter_suv, self.filter_sedan]
        self.filter_all.stateChanged.connect(self._on_all_categories_changed)
        for chk in (self.filter_all, self.filter_sport, self.filter_suv, self.filter_sedan):
            chk.setFixedHeight(28)
            f_layout.addWidget(chk)
        for chk in self.category_checks:
            chk.stateChanged.connect(self._on_specific_category_changed)
        f_layout.addSpacing(18)
        price_title = muted_label("FİYAT ARALIĞI (GÜNLÜK)", True)
        price_title.setStyleSheet("font-size: 13px; font-weight: 900; letter-spacing: 1px;")
        f_layout.addWidget(price_title)
        self.price_slider = QSlider(Qt.Horizontal)
        self.price_slider.setRange(5000, 50000)
        self.price_slider.setValue(50000)
        f_layout.addWidget(self.price_slider)
        price_row = QHBoxLayout()
        price_row.addWidget(muted_label("₺5.000", False))
        price_row.addStretch()
        price_row.addWidget(muted_label("₺50.000+", False))
        f_layout.addLayout(price_row)
        f_layout.addSpacing(18)
        fuel_title = muted_label("MOTOR & YAKIT", True)
        fuel_title.setStyleSheet("font-size: 13px; font-weight: 900; letter-spacing: 1px;")
        f_layout.addWidget(fuel_title)
        chip_row = QGridLayout()
        chip_row.setHorizontalSpacing(8)
        chip_row.setVerticalSpacing(8)
        self.fuel_chips = []
        for index, text in enumerate(("Benzin", "Dizel", "Elektrik", "Hibrit")):
            chip = QPushButton(text)
            chip.setObjectName("Chip")
            chip.setCheckable(True)
            chip.setChecked(True)
            self.fuel_chips.append(chip)
            chip.clicked.connect(self.reload_browse)
            chip_row.addWidget(chip, index // 3, index % 3)
        f_layout.addLayout(chip_row)
        f_layout.addSpacing(32)
        apply_btn = QPushButton("Uygula")
        apply_btn.setObjectName("ApplyFilter")
        apply_btn.setFixedHeight(46)
        apply_btn.clicked.connect(self.reload_browse)
        f_layout.addWidget(apply_btn)
        f_layout.addStretch()
        root.addWidget(filters)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        self.browse_content = QWidget()
        self.browse_grid = QGridLayout(self.browse_content)
        self.browse_grid.setContentsMargins(0, 0, 0, 0)
        self.browse_grid.setHorizontalSpacing(24)
        self.browse_grid.setVerticalSpacing(26)
        scroll.setWidget(self.browse_content)
        root.addWidget(scroll, 1)
        self.reload_browse()
        return page

    def _rentals_view(self) -> QWidget:
        scroll, layout = self._page_shell()
        top = QHBoxLayout()
        top.addWidget(title_label("Sürüşlerim & Rezervasyonlar"))
        top.addStretch()
        download = QPushButton("⇩ Geçmişi İndir")
        download.setObjectName("TrackerOutline")
        download.setFixedHeight(48)
        download.clicked.connect(self.download_reservation_history)
        top.addWidget(download)
        layout.addLayout(top)

        self.active_tracker = ActiveTrackerFrame()
        self.active_tracker_layout = QHBoxLayout(self.active_tracker)
        self.active_tracker_layout.setContentsMargins(36, 36, 36, 36)
        self.active_tracker_layout.setSpacing(40)
        layout.addWidget(self.active_tracker)

        layout.addWidget(title_label("Geçmiş İşlemler", "SectionTitle"))
        self.res_table = QTableWidget()
        self.res_table.setObjectName("HistoryTable")
        self.res_table.setColumnCount(6)
        self.res_table.setHorizontalHeaderLabels(["Rezervasyon ID", "Araç", "Tarih Aralığı", "Tutar", "Durum", "İşlem"])
        self.res_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self.res_table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        self.res_table.horizontalHeader().setSectionResizeMode(2, QHeaderView.Stretch)
        self.res_table.horizontalHeader().setSectionResizeMode(3, QHeaderView.ResizeToContents)
        self.res_table.horizontalHeader().setSectionResizeMode(4, QHeaderView.ResizeToContents)
        self.res_table.horizontalHeader().setSectionResizeMode(5, QHeaderView.ResizeToContents)
        self.res_table.horizontalHeader().setDefaultAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        self.res_table.verticalHeader().hide()
        self.res_table.setShowGrid(False)
        self.res_table.setAlternatingRowColors(False)
        self.res_table.setSelectionMode(QAbstractItemView.NoSelection)
        self.res_table.setFocusPolicy(Qt.NoFocus)
        self.res_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.res_table.setMinimumHeight(210)
        layout.addWidget(self.res_table)
        return scroll

    def _campaigns_view(self) -> QWidget:
        scroll, layout = self._page_shell()
        layout.setSpacing(20)
        header = QWidget()
        header_layout = QVBoxLayout(header)
        header_layout.setContentsMargins(0, 0, 0, 0)
        header_layout.setSpacing(4)
        header_layout.addWidget(title_label("Size Özel Ayrıcalıklar"))
        header_layout.addWidget(muted_label("Elite seviyesine özel kampanyalarınız.", True))
        layout.addWidget(header)

        self.campaign_content = QVBoxLayout()
        self.campaign_content.setSpacing(28)
        layout.addLayout(self.campaign_content)
        return scroll

    def _profile_view(self) -> QWidget:
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll.setObjectName("ProfileScroll")
        page = QWidget()
        page.setObjectName("ProfilePage")
        root = QHBoxLayout(page)
        root.setContentsMargins(36, 36, 36, 36)
        root.setSpacing(28)
        side = card_frame("ProfileSidebar")
        side.setFixedWidth(344)
        side.setMinimumHeight(612)
        s_layout = QVBoxLayout(side)
        s_layout.setContentsMargins(28, 28, 28, 28)
        s_layout.setSpacing(16)

        avatar_holder = QFrame()
        avatar_holder.setStyleSheet("background: transparent; border: none;")
        avatar_holder.setFixedSize(170, 154)
        self.profile_avatar = RoundImageLabel(self._user_avatar_path(), 132)
        self.profile_avatar.setParent(avatar_holder)
        self.profile_avatar.move(19, 0)
        avatar_edit = QPushButton("Fotoğrafı Değiştir", avatar_holder)
        avatar_edit.setObjectName("AvatarEdit")
        avatar_edit.setFixedSize(138, 38)
        avatar_edit.setCursor(Qt.PointingHandCursor)
        avatar_edit.setToolTip("Profil fotoğrafını değiştir")
        avatar_edit.move(16, 108)
        avatar_edit.clicked.connect(self.change_profile_avatar)
        s_layout.addWidget(avatar_holder, alignment=Qt.AlignCenter)

        self.profile_display_name = QLabel(self.user["full_name"])
        self.profile_display_name.setObjectName("ProfileName")
        self.profile_display_name.setAlignment(Qt.AlignCenter)
        s_layout.addWidget(self.profile_display_name)
        self.profile_member_label = QLabel(pretty(self.user["member_status"]))
        self.profile_member_label.setObjectName("ProfileMember")
        self.profile_member_label.setAlignment(Qt.AlignCenter)
        s_layout.addWidget(self.profile_member_label)
        s_layout.addSpacing(8)
        s_layout.addWidget(self._profile_separator())
        stats = QHBoxLayout()
        stats.setContentsMargins(14, 8, 14, 8)
        stats.addWidget(self._profile_stat("12", "Kiralama"))
        stat_line = QFrame()
        stat_line.setFrameShape(QFrame.VLine)
        stat_line.setStyleSheet(f"background: {BORDER_DIM}; max-width: 1px;")
        stats.addWidget(stat_line)
        stats.addWidget(self._profile_stat("4.5K", "Puan"))
        s_layout.addLayout(stats)
        s_layout.addWidget(self._profile_separator())
        s_layout.addSpacing(12)
        self.profile_nav_buttons: list[QPushButton] = []
        for row, (icon, text) in enumerate(
            [
                ("♙", "Kişisel Bilgiler"),
                ("▤", "Ödeme Yöntemleri"),
                ("", "Ehliyet & Belgeler"),
                ("▣", "Güvenlik"),
            ]
        ):
            btn = QPushButton(f"{icon}   {text}".strip())
            btn.setObjectName("ProfileNav")
            btn.setCheckable(True)
            btn.setFixedHeight(50)
            btn.clicked.connect(lambda _, index=row: self.set_profile_tab(index))
            self.profile_nav_buttons.append(btn)
            s_layout.addWidget(btn)
        s_layout.addStretch()
        root.addWidget(side)

        content = card_frame("ProfileContent")
        content.setMinimumHeight(612)
        c_layout = QVBoxLayout(content)
        c_layout.setContentsMargins(28, 28, 28, 28)
        self.profile_stack = QStackedWidget()
        self.profile_stack.setObjectName("ProfileStack")
        self.profile_stack.addWidget(self._profile_personal())
        self.profile_stack.addWidget(self._profile_payment())
        self.profile_stack.addWidget(self._profile_documents())
        self.profile_stack.addWidget(self._profile_security())
        c_layout.addWidget(self.profile_stack)
        root.addWidget(content, 1)
        self.set_profile_tab(0)
        scroll.setWidget(page)
        self.profile_scroll = scroll
        return scroll

    def _profile_personal(self) -> QWidget:
        page = QWidget()
        page.setObjectName("ProfileTabPage")
        layout = QVBoxLayout(page)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(24)
        layout.addWidget(title_label("Kişisel Bilgiler", "SectionTitle"))
        names = self.user["full_name"].split(" ", 1)
        self.profile_name = QLineEdit(names[0])
        self.profile_surname = QLineEdit(names[1] if len(names) > 1 else "")
        self.profile_email = QLineEdit(self.user["email"])
        self.profile_email.setReadOnly(True)
        self.profile_phone = QLineEdit(self.user.get("phone", ""))
        self.profile_address = QLineEdit(self._profile_address_text())
        grid = QGridLayout()
        grid.setHorizontalSpacing(24)
        grid.setVerticalSpacing(22)
        grid.addWidget(self._profile_form_group("AD", "♙", self.profile_name), 0, 0)
        grid.addWidget(self._profile_form_group("SOYAD", "♙", self.profile_surname), 0, 1)
        grid.addWidget(self._profile_form_group("E-POSTA ADRESİ", "✉", self.profile_email), 1, 0)
        grid.addWidget(self._profile_form_group("TELEFON NUMARASI", "⌕", self.profile_phone), 1, 1)
        grid.addWidget(self._profile_form_group("EV ADRESİ", "⌖", self.profile_address), 2, 0, 1, 2)
        layout.addLayout(grid)
        save = QPushButton("Değişiklikleri Kaydet")
        save.setObjectName("ProfileSave")
        save.setFixedSize(212, 52)
        save.clicked.connect(self.save_profile)
        layout.addWidget(save, alignment=Qt.AlignLeft)
        layout.addStretch()
        return page

    def _profile_payment(self) -> QWidget:
        page = QWidget()
        page.setObjectName("ProfileTabPage")
        layout = QVBoxLayout(page)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(16)
        layout.addWidget(title_label("Kayıtlı Kartlarım", "SectionTitle"))
        self.payment_methods_layout = QVBoxLayout()
        self.payment_methods_layout.setSpacing(16)
        layout.addLayout(self.payment_methods_layout)
        add = QPushButton("+ Yeni Kart Ekle")
        add.setObjectName("TrackerOutline")
        add.setFixedHeight(50)
        add.clicked.connect(self.add_profile_payment_method)
        layout.addWidget(add)
        layout.addStretch()
        self.reload_profile_payments()
        return page

    def _profile_documents(self) -> QWidget:
        page = QWidget()
        page.setObjectName("ProfileTabPage")
        layout = QVBoxLayout(page)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(18)
        layout.addWidget(title_label("Kimlik & Ehliyet Bilgileri", "SectionTitle"))
        note = muted_label("Prototipte gerçek belge gerekmez; 11 haneli demo TC ve 6 haneli demo ehliyet no kullanabilirsiniz.", False)
        note.setWordWrap(True)
        layout.addWidget(note)
        save_hint = muted_label("Bilgileri girdikten sonra aşağıdaki kaydet butonuna basın; doğrulandıktan sonra değiştirilemez.", True)
        layout.addWidget(save_hint)
        self.identity_no = QLineEdit(self.user.get("identity_no", ""))
        self.identity_no.setPlaceholderText("Örn: 11111111111")
        self.identity_no.setMaxLength(DatabaseManager.IDENTITY_NO_LENGTH)
        self.license_no = QLineEdit(self.user.get("license_no", ""))
        self.license_no.setPlaceholderText("Örn: 123456")
        self.license_no.setMaxLength(DatabaseManager.LICENSE_NO_LENGTH)
        fields = QGridLayout()
        fields.setHorizontalSpacing(22)
        fields.setVerticalSpacing(14)
        fields.addWidget(self._profile_form_group("TC KİMLİK NO", "▣", self.identity_no), 0, 0)
        fields.addWidget(self._profile_form_group("EHLİYET NO", "▤", self.license_no), 0, 1)
        layout.addLayout(fields)
        self.documents_save_btn = QPushButton("Doğrula ve Kaydet")
        self.documents_save_btn.setObjectName("ProfileSave")
        self.documents_save_btn.setFixedSize(196, 52)
        self.documents_save_btn.setCursor(Qt.PointingHandCursor)
        self.documents_save_btn.setToolTip("TC kimlik ve ehliyet bilgilerini doğrulayıp kaydeder.")
        self.documents_save_btn.clicked.connect(self.save_profile_documents)
        layout.addWidget(self.documents_save_btn, alignment=Qt.AlignLeft)
        layout.addWidget(self._profile_separator())
        layout.addWidget(title_label("Doğrulanmış Belgeler", "SectionTitle"))
        self.documents_list_layout = QVBoxLayout()
        self.documents_list_layout.setSpacing(14)
        layout.addLayout(self.documents_list_layout)
        layout.addStretch()
        self._sync_document_input_state()
        self.reload_profile_documents()
        return page

    def _profile_security(self) -> QWidget:
        page = QWidget()
        page.setObjectName("ProfileTabPage")
        layout = QVBoxLayout(page)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(20)
        layout.addWidget(title_label("Şifre Değiştir", "SectionTitle"))
        self.current_password = QLineEdit()
        self.current_password.setEchoMode(QLineEdit.Password)
        self.current_password.setPlaceholderText("••••••••")
        self.new_password = QLineEdit()
        self.new_password.setEchoMode(QLineEdit.Password)
        self.new_password.setPlaceholderText("••••••••")
        layout.addWidget(self._profile_form_group("MEVCUT ŞİFRE", "", self.current_password))
        layout.addWidget(self._profile_form_group("YENİ ŞİFRE", "", self.new_password))
        btn = QPushButton("Şifreyi Güncelle")
        btn.setObjectName("ProfileSave")
        btn.setFixedSize(178, 52)
        btn.clicked.connect(self.change_profile_password)
        layout.addWidget(btn, alignment=Qt.AlignLeft)
        layout.addStretch()
        return page

    def _profile_separator(self) -> QFrame:
        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet(f"background: {BORDER_DIM}; max-height: 1px;")
        return line

    def _profile_stat(self, value: str, label: str) -> QWidget:
        box = QWidget()
        box.setStyleSheet("background: transparent;")
        layout = QVBoxLayout(box)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(4)
        val = QLabel(value)
        val.setObjectName("ProfileStatValue")
        val.setAlignment(Qt.AlignCenter)
        lbl = QLabel(label)
        lbl.setObjectName("ProfileStatLabel")
        lbl.setAlignment(Qt.AlignCenter)
        layout.addWidget(val)
        layout.addWidget(lbl)
        return box

    def _profile_address_text(self) -> str:
        address = self.user.get("address", "")
        return address.replace("Besiktas", "Beşiktaş").replace("Istanbul", "İstanbul")

    def _profile_form_group(self, label: str, icon: str, line_edit: QLineEdit) -> QWidget:
        group = QWidget()
        group.setStyleSheet("background: transparent;")
        layout = QVBoxLayout(group)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)
        lbl = QLabel(label)
        lbl.setObjectName("ProfileFieldLabel")
        layout.addWidget(lbl)
        wrapper = QFrame()
        wrapper.setObjectName("ProfileInput")
        wrapper.setFixedHeight(56)
        row = QHBoxLayout(wrapper)
        row.setContentsMargins(18, 0, 18, 0)
        row.setSpacing(14)
        icon_label = QLabel(icon)
        icon_label.setObjectName("ProfileInputIcon")
        icon_label.setFixedWidth(26)
        icon_label.setAlignment(Qt.AlignCenter)
        row.addWidget(icon_label)
        line_edit.setObjectName("ProfileLineEdit")
        row.addWidget(line_edit, 1)
        layout.addWidget(wrapper)
        return group

    def _sync_document_input_state(self) -> None:
        if not hasattr(self, "identity_no"):
            return
        identity_locked = bool((self.user.get("identity_no") or "").strip())
        license_locked = bool((self.user.get("license_no") or "").strip())
        for line_edit, locked, tooltip in (
            (self.identity_no, identity_locked, "TC kimlik numarası doğrulandıktan sonra değiştirilemez."),
            (self.license_no, license_locked, "Ehliyet numarası doğrulandıktan sonra değiştirilemez."),
        ):
            line_edit.setReadOnly(locked)
            line_edit.setToolTip(tooltip if locked else "")
            line_edit.setStyleSheet(
                "background: transparent; border: none; padding: 0; font-size: 17px; font-weight: 650; color: rgba(255,255,255,135);"
                if locked
                else "background: transparent; border: none; padding: 0; font-size: 17px; font-weight: 650;"
            )
        verified = self.db.has_verified_documents(self.user["id"])
        if hasattr(self, "documents_save_btn"):
            self.documents_save_btn.setText("Doğrulandı" if verified else "Doğrula ve Kaydet")
            self.documents_save_btn.setEnabled(not verified)

    def set_profile_tab(self, index: int) -> None:
        self.profile_stack.setCurrentIndex(index)
        for row, btn in enumerate(self.profile_nav_buttons):
            btn.setChecked(row == index)
        if hasattr(self, "profile_scroll"):
            QTimer.singleShot(0, lambda: self.profile_scroll.verticalScrollBar().setValue(0))
        if index == 1:
            self.reload_profile_payments()
        elif index == 2:
            self.user = self.db.get_user(self.user["id"])
            if hasattr(self, "identity_no"):
                self.identity_no.setText(self.user.get("identity_no", ""))
                self.license_no.setText(self.user.get("license_no", ""))
            self._sync_document_input_state()
            self.reload_profile_documents()

    def reload_profile_payments(self) -> None:
        if not hasattr(self, "payment_methods_layout"):
            return
        clear_layout(self.payment_methods_layout)
        for method in self.db.list_payment_methods(self.user["id"]):
            self.payment_methods_layout.addWidget(self._profile_payment_row(method))

    def _profile_payment_row(self, method: dict) -> QWidget:
        row = QFrame()
        row.setObjectName("PaymentCardActive" if method.get("is_default") else "PaymentCard")
        row.setFixedHeight(84)
        layout = QHBoxLayout(row)
        layout.setContentsMargins(24, 0, 20, 0)
        layout.setSpacing(24)
        brand = QLabel("●●" if method["card_type"].lower() == "mastercard" else "VISA")
        brand.setObjectName("CardBrand")
        brand.setFixedWidth(48)
        layout.addWidget(brand)
        number = QLabel(method["masked_number"])
        number.setObjectName("CardNumber")
        layout.addWidget(number, 1)
        expiry = QLabel(method["expiry"])
        expiry.setObjectName("CardExpiry")
        expiry.setFixedWidth(70)
        layout.addWidget(expiry)
        delete = QPushButton()
        delete.setObjectName("IconOnly")
        delete.setIcon(self.style().standardIcon(QStyle.SP_TrashIcon))
        delete.setFixedSize(34, 34)
        delete.setToolTip("Kartı sil")
        delete.clicked.connect(lambda: self.delete_profile_payment_method(method["id"]))
        layout.addWidget(delete)
        return row

    def add_profile_payment_method(self) -> None:
        dialog = QDialog(self)
        dialog.setWindowTitle("Yeni Kart Ekle")
        dialog.setStyleSheet(APP_QSS)
        layout = QVBoxLayout(dialog)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(14)
        layout.addWidget(title_label("Yeni Kart Ekle", "SectionTitle"))
        card_type = QComboBox()
        card_type.addItems(["Visa", "Mastercard"])
        last4 = QLineEdit()
        last4.setPlaceholderText("Son 4 hane")
        expiry = QLineEdit()
        expiry.setPlaceholderText("AA/YY")
        type_label = QLabel("KART TİPİ")
        type_label.setObjectName("ProfileFieldLabel")
        layout.addWidget(type_label)
        card_type.setFixedHeight(48)
        layout.addWidget(card_type)
        layout.addWidget(self._profile_form_group("SON 4 HANE", "▤", last4))
        layout.addWidget(self._profile_form_group("SON KULLANMA", "▣", expiry))
        buttons = QHBoxLayout()
        cancel = QPushButton("Vazgeç")
        cancel.setObjectName("TrackerOutline")
        cancel.clicked.connect(dialog.reject)
        save = QPushButton("Kaydet")
        save.setObjectName("ProfileSave")
        save.clicked.connect(dialog.accept)
        buttons.addStretch()
        buttons.addWidget(cancel)
        buttons.addWidget(save)
        layout.addLayout(buttons)
        if dialog.exec_() != QDialog.Accepted:
            return
        clean_last4 = "".join(ch for ch in last4.text() if ch.isdigit())[-4:]
        if len(clean_last4) != 4 or not expiry.text().strip():
            self.toast("Kart Eklenemedi", "Son 4 hane ve son kullanma tarihi zorunlu.")
            return
        self.db.add_payment_method(self.user["id"], card_type.currentText(), f"**** **** **** {clean_last4}", expiry.text().strip())
        self.reload_profile_payments()
        self.toast("Kart Eklendi", "Yeni ödeme yöntemi kaydedildi.")

    def delete_profile_payment_method(self, method_id: int) -> None:
        self.db.delete_payment_method(method_id, self.user["id"])
        self.reload_profile_payments()
        self.toast("Kart Silindi", "Ödeme yöntemi hesabınızdan kaldırıldı.")

    def _profile_doc_row(self, doc: dict) -> QWidget:
        is_done = self._profile_doc_is_done(doc)
        row = QFrame()
        row.setObjectName("DocCard")
        row.setFixedHeight(82)
        layout = QHBoxLayout(row)
        layout.setContentsMargins(22, 0, 18, 0)
        layout.setSpacing(16)
        icon = QLabel("✓" if is_done else "◷")
        icon.setObjectName("DocIconSuccess" if is_done else "DocIconPending")
        icon.setFixedSize(24, 24)
        icon.setAlignment(Qt.AlignCenter)
        layout.addWidget(icon)
        text = QVBoxLayout()
        text.setSpacing(3)
        title = QLabel(self._profile_doc_title(doc["title"]))
        title.setStyleSheet("font-size: 17px; font-weight: 900;")
        detail = QLabel(self._profile_doc_detail(doc))
        detail.setObjectName("SmallMuted")
        text.addWidget(title)
        text.addWidget(detail)
        layout.addLayout(text, 1)
        action = QPushButton("Güncelle" if is_done else "Doldur")
        action.setObjectName("IconOnly" if is_done else "TrackerOutline")
        action.clicked.connect(lambda: self.update_profile_document(doc))
        layout.addWidget(action)
        return row

    def _profile_doc_title(self, title: str) -> str:
        return {
            "Surucu Belgesi": "Sürücü Belgesi",
            "TC Kimlik Karti": "TC Kimlik Kartı",
            "Adres Kaydi": "Adres Kaydı (İkametgah)",
        }.get(title, title)

    def _profile_doc_detail(self, doc: dict) -> str:
        if doc["title"] == "TC Kimlik Karti":
            identity_no = self.user.get("identity_no", "")
            return f"Doğrulandı - TC: {self._mask_identity(identity_no)}" if identity_no else "TC kimlik numarası bekleniyor"
        if doc["title"] == "Surucu Belgesi":
            license_no = self.user.get("license_no", "")
            return f"Doğrulandı - Belge No: {self._mask_license(license_no)}" if license_no else "Ehliyet belge numarası bekleniyor"
        detail = doc["detail"].replace("Gecerlilik", "Geçerlilik").replace("Dogrulandi", "Doğrulandı")
        if doc["status"] == "Dogrulandi" and detail != "Doğrulandı":
            return f"Doğrulandı - {detail}"
        return pretty(doc["status"])

    def _profile_doc_is_done(self, doc: dict) -> bool:
        if doc["title"] == "TC Kimlik Karti":
            return bool(self.user.get("identity_no", ""))
        if doc["title"] == "Surucu Belgesi":
            return bool(self.user.get("license_no", ""))
        return doc["status"] == "Dogrulandi"

    @staticmethod
    def _mask_identity(identity_no: str) -> str:
        return f"{identity_no[:2]}*******{identity_no[-2:]}" if len(identity_no) == 11 else "***********"

    @staticmethod
    def _mask_license(license_no: str) -> str:
        clean = license_no.strip()
        return f"{clean[:2]}***{clean[-3:]}" if len(clean) > 6 else "*****"

    def reload_profile_documents(self) -> None:
        if not hasattr(self, "documents_list_layout"):
            return
        clear_layout(self.documents_list_layout)
        for doc in self.db.list_documents(self.user["id"]):
            self.documents_list_layout.addWidget(self._profile_doc_row(doc))

    def update_profile_document(self, doc: dict) -> None:
        if doc["title"] == "TC Kimlik Karti" and hasattr(self, "identity_no"):
            self.identity_no.setFocus()
            return
        if doc["title"] == "Surucu Belgesi" and hasattr(self, "license_no"):
            self.license_no.setFocus()
            return
        self.db.add_notification(self.user["id"], "Belge guncelleme", f"{self._profile_doc_title(doc['title'])} guncelleme talebi alindi.", "info")
        self.toast("Belge Güncelleme", f"{self._profile_doc_title(doc['title'])} güncelleme talebi alındı.")

    def change_profile_password(self) -> None:
        if self.db.change_password(self.user["id"], self.current_password.text(), self.new_password.text()):
            self.current_password.clear()
            self.new_password.clear()
            self.toast("Güvenlik", "Şifreniz başarıyla güncellendi.")
            return
        self.toast("Güvenlik", "Mevcut şifre hatalı veya yeni şifre en az 8 karakter değil.")

    def _support_view(self) -> QWidget:
        page = QWidget()
        root = QHBoxLayout(page)
        root.setContentsMargins(36, 36, 36, 36)
        root.setSpacing(28)

        panel = card_frame("SupportPanel")
        panel.setMinimumHeight(650)
        p_layout = QVBoxLayout(panel)
        p_layout.setContentsMargins(28, 28, 28, 28)
        p_layout.setSpacing(22)

        hero = QFrame()
        hero.setObjectName("SupportHero")
        hero.setMinimumHeight(190)
        h_layout = QVBoxLayout(hero)
        h_layout.setContentsMargins(28, 26, 28, 26)
        h_layout.setSpacing(10)
        eyebrow = QLabel("ELITE CONCIERGE")
        eyebrow.setObjectName("SupportEyebrow")
        h_layout.addWidget(eyebrow)
        heading = QLabel("Yolculuğunuz İçin\nTek Nokta Destek")
        heading.setObjectName("SupportTitle")
        h_layout.addWidget(heading)
        desc = QLabel("Rezervasyon, teslimat, vale ve üyelik talepleriniz için SIZCAR ekibi çevrimiçi.")
        desc.setObjectName("SupportText")
        desc.setWordWrap(True)
        h_layout.addWidget(desc)
        h_layout.addStretch()
        p_layout.addWidget(hero)

        service_grid = QGridLayout()
        service_grid.setHorizontalSpacing(16)
        service_grid.setVerticalSpacing(16)
        services = [
            ("⌁", "VIP Vale", "Teslimat ve iade süreci"),
            ("↻", "Süre Uzatma", "Aktif kiralamanızı yönetin"),
            ("◈", "Rezervasyon", "Tarih, araç ve ödeme desteği"),
            ("✦", "Elite Öncelik", "Öncelikli concierge hattı"),
        ]
        for index, item in enumerate(services):
            service_grid.addWidget(self._support_card(*item), index // 2, index % 2)
        p_layout.addLayout(service_grid)
        p_layout.addStretch()

        contact_row = QHBoxLayout()
        contact_row.setSpacing(18)
        contact_row.addWidget(self._support_contact_card("☎", "VIP Hat", "0850 123 45 67"))
        contact_row.addWidget(self._support_contact_card("✉", "E-Posta", "concierge@sizcar.com"))
        p_layout.addLayout(contact_row)
        root.addWidget(panel, 1)

        chat = card_frame("SupportChat")
        chat.setFixedWidth(458)
        chat.setMinimumHeight(650)
        c_layout = QVBoxLayout(chat)
        c_layout.setContentsMargins(0, 0, 0, 0)
        c_layout.setSpacing(0)

        header = QFrame()
        header.setObjectName("ChatHeader")
        header.setFixedHeight(98)
        hrow = QHBoxLayout(header)
        hrow.setContentsMargins(24, 16, 24, 16)
        avatar = QLabel("☏")
        avatar.setObjectName("AgentAvatar")
        avatar.setFixedSize(48, 48)
        avatar.setAlignment(Qt.AlignCenter)
        hrow.addWidget(avatar)
        agent = QVBoxLayout()
        agent.setSpacing(2)
        agent_title = QLabel("Canlı Destek")
        agent_title.setObjectName("AgentTitle")
        agent_status = QLabel("●  Çevrimiçi")
        agent_status.setObjectName("AgentStatus")
        agent_status.setStyleSheet(f"color: {TEXT_MUTED}; font-size: 12px;")
        agent.addWidget(agent_title)
        agent.addWidget(agent_status)
        hrow.addLayout(agent)
        hrow.addStretch()
        c_layout.addWidget(header)

        self.support_session_message_ids: set[int] = set()
        self.chat_scroll = QScrollArea()
        self.chat_scroll.setWidgetResizable(True)
        self.chat_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.chat_messages_widget = QWidget()
        self.chat_messages_widget.setStyleSheet("background: transparent;")
        self.chat_messages_layout = QVBoxLayout(self.chat_messages_widget)
        self.chat_messages_layout.setContentsMargins(24, 22, 24, 22)
        self.chat_messages_layout.setSpacing(16)
        self.chat_scroll.setWidget(self.chat_messages_widget)
        c_layout.addWidget(self.chat_scroll, 1)

        footer = QFrame()
        footer.setObjectName("ChatFooter")
        footer.setFixedHeight(84)
        row = QHBoxLayout(footer)
        row.setContentsMargins(18, 14, 18, 14)
        row.setSpacing(12)
        attach = QPushButton("⌘")
        attach.setObjectName("AttachButton")
        attach.setFixedSize(28, 40)
        attach.clicked.connect(lambda: self.toast("Dosya", "Dosya ekleme alanı hazır."))
        row.addWidget(attach)
        self.chat_input = QLineEdit()
        self.chat_input.setPlaceholderText("Mesajınızı yazın...")
        self.chat_input.setObjectName("ChatInput")
        self.chat_input.returnPressed.connect(self.send_support_message)
        row.addWidget(self.chat_input, 1)
        send = QPushButton("▸")
        send.setObjectName("SendButton")
        send.setFixedSize(34, 40)
        send.clicked.connect(self.send_support_message)
        row.addWidget(send)
        c_layout.addWidget(footer)
        root.addWidget(chat)
        self.reload_chat()
        return page

    def _support_card(self, icon: str, title: str, text: str) -> QWidget:
        card = QFrame()
        card.setObjectName("SupportCard")
        card.setMinimumHeight(112)
        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 18, 20, 18)
        layout.setSpacing(6)
        icon_label = QLabel(icon)
        icon_label.setObjectName("SupportCardIcon")
        layout.addWidget(icon_label)
        title_label_widget = QLabel(title)
        title_label_widget.setObjectName("SupportCardTitle")
        layout.addWidget(title_label_widget)
        text_label = QLabel(text)
        text_label.setObjectName("SupportCardText")
        text_label.setWordWrap(True)
        layout.addWidget(text_label)
        return card

    def _support_contact_card(self, icon: str, title: str, value: str) -> QWidget:
        card = QFrame()
        card.setObjectName("SupportCard")
        card.setMinimumHeight(118)
        layout = QVBoxLayout(card)
        layout.setContentsMargins(20, 18, 20, 18)
        layout.setSpacing(6)
        icon_label = QLabel(icon)
        icon_label.setObjectName("SupportCardIcon")
        icon_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(icon_label)
        title_label_widget = QLabel(title)
        title_label_widget.setObjectName("SupportCardTitle")
        title_label_widget.setAlignment(Qt.AlignCenter)
        layout.addWidget(title_label_widget)
        value_label = QLabel(value)
        value_label.setObjectName("SupportCardText")
        value_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(value_label)
        return card

    def switch_page(self, key: str) -> None:
        self.current_page = key
        for nav_key, btn in self.nav_buttons.items():
            btn.setChecked(nav_key == key)
        self.stack.setCurrentWidget(self.pages[key])
        if key == "rentals":
            self.reload_reservations()
        elif key == "campaigns":
            self.reload_campaigns()
        elif key == "browse":
            self.reload_browse()
        elif key == "home" and hasattr(self, "home_grid"):
            self._populate_home_grid()
        elif key == "profile" and hasattr(self, "payment_methods_layout"):
            self.reload_profile_payments()
        elif key == "support" and hasattr(self, "chat_messages_layout"):
            self.reload_chat()
        repolish_widget_tree(self.pages[key])

    def _on_all_categories_changed(self, state: int) -> None:
        if state == Qt.Checked:
            for chk in getattr(self, "category_checks", []):
                chk.blockSignals(True)
                chk.setChecked(False)
                chk.blockSignals(False)
        if hasattr(self, "browse_grid"):
            self.reload_browse()

    def _on_specific_category_changed(self) -> None:
        if any(chk.isChecked() for chk in getattr(self, "category_checks", [])):
            self.filter_all.blockSignals(True)
            self.filter_all.setChecked(False)
            self.filter_all.blockSignals(False)
        else:
            self.filter_all.blockSignals(True)
            self.filter_all.setChecked(True)
            self.filter_all.blockSignals(False)
        if hasattr(self, "browse_grid"):
            self.reload_browse()

    def _tick(self) -> None:
        now = datetime.now()
        self.clock.setText(f"{now.strftime('%H:%M')}\n{now.strftime('%d.%m.%Y')}")

    def toast(self, title: str, message: str) -> None:
        if not hasattr(self, "_active_toasts"):
            self._active_toasts = []
        toast = ToastMessage(self, title, message, "success" if "Kaydedildi" in title or "Güncellendi" in title else "info")
        self._active_toasts.append(toast)
        toast.destroyed.connect(lambda: self._active_toasts.remove(toast) if toast in self._active_toasts else None)
        toast.show_animated()

    def show_notifications(self) -> None:
        notifications = self.db.list_notifications(self.user["id"])
        if hasattr(self, "notification_popup") and self.notification_popup.isVisible():
            self.notification_popup.close()
            return
        self.notification_popup = NotificationPopup(self, notifications, self._mark_notifications_read)
        global_pos = self.notif_btn.mapToGlobal(self.notif_btn.rect().bottomRight())
        global_pos.setX(global_pos.x() - self.notification_popup.width())
        global_pos.setY(global_pos.y() + 10)
        self.notification_popup.move(global_pos)
        self.notification_popup.show()

    def _mark_notifications_read(self) -> None:
        self.db.mark_notifications_read(self.user["id"])
        self.update_notification_indicator()
        self.toast("Bildirimler", "Tüm bildirimler okundu olarak işaretlendi.")

    def update_notification_indicator(self) -> None:
        if not hasattr(self, "notification_dot"):
            return
        unread = sum(1 for notif in self.db.list_notifications(self.user["id"]) if not notif["is_read"])
        self.notification_dot.setVisible(unread > 0)
        self.notif_btn.setToolTip(f"{unread} okunmamış bildirim" if unread else "Bildirimler")

    def _rotate_home_cards(self) -> None:
        if (
            self.current_page != "home"
            or not self.isVisible()
            or not hasattr(self, "home_grid")
            or self.home_carousel_animating
            or self.modal_flow_open
        ):
            return
        self.home_carousel_animating = True
        effect = self.home_grid_widget.graphicsEffect()
        if not isinstance(effect, QGraphicsOpacityEffect):
            effect = QGraphicsOpacityEffect(self.home_grid_widget)
            self.home_grid_widget.setGraphicsEffect(effect)
        effect.setOpacity(1.0)
        self.home_fade_out = QPropertyAnimation(effect, b"opacity", self)
        self.home_fade_out.setDuration(320)
        self.home_fade_out.setStartValue(1.0)
        self.home_fade_out.setEndValue(0.0)
        self.home_fade_out.setEasingCurve(QEasingCurve.OutCubic)
        self.home_fade_out.finished.connect(lambda: self._swap_home_cards_with_fade(effect))
        self.home_fade_out.start()

    def _swap_home_cards_with_fade(self, effect: QGraphicsOpacityEffect) -> None:
        if self.modal_flow_open:
            self._finish_home_carousel(effect)
            return
        self.home_page = 1 - self.home_page
        self._populate_home_grid()
        self.home_fade_in = QPropertyAnimation(effect, b"opacity", self)
        self.home_fade_in.setDuration(420)
        self.home_fade_in.setStartValue(0.0)
        self.home_fade_in.setEndValue(1.0)
        self.home_fade_in.setEasingCurve(QEasingCurve.InOutCubic)
        self.home_fade_in.finished.connect(lambda: self._finish_home_carousel(effect))
        self.home_fade_in.start()

    def _finish_home_carousel(self, effect: QGraphicsOpacityEffect) -> None:
        effect.setOpacity(1.0)
        self.home_grid_widget.setGraphicsEffect(None)
        self.home_carousel_animating = False

    def _populate_home_grid(self) -> None:
        clear_layout(self.home_grid)
        cars = self.db.list_cars()[:6]
        start = self.home_page * 3
        columns = self._home_column_count()
        self.home_columns = columns
        for index, car in enumerate(cars[start : start + 3]):
            self.home_grid.addWidget(HomeFleetCard(self.db, car, self.open_car_detail), index // columns, index % columns)
        repolish_widget_tree(self.home_grid_widget)

    def _home_column_count(self) -> int:
        width = self.width()
        return 3 if width >= 1700 else 2

    def reload_browse(self) -> None:
        clear_layout(self.browse_grid)
        categories = None
        if not self.filter_all.isChecked():
            categories = [
                value
                for chk, value in ((self.filter_sport, "Super Sport"), (self.filter_suv, "Luks SUV"), (self.filter_sedan, "Executive Sedan"))
                if chk.isChecked()
            ]
            if not categories:
                categories = None
        selected_fuels = [chip.text() for chip in self.fuel_chips if chip.isChecked()]
        fuels = None if len(selected_fuels) == len(self.fuel_chips) else selected_fuels
        cars = self.db.list_cars(self.global_search.text(), categories=categories, fuels=fuels, max_price=self.price_slider.value())
        for index, car in enumerate(cars):
            self.browse_grid.addWidget(FleetCarCard(self.db, car, self.open_car_detail, self.open_booking), index // 3, index % 3)
        self.browse_grid.setRowStretch((len(cars) // 3) + 1, 1)
        repolish_widget_tree(self.browse_content)

    def reload_reservations(self) -> None:
        reservations = self.db.list_reservations(self.user["id"])
        active = self._active_reservation(reservations)
        self._render_active_tracker(active)

        active_id = active["id"] if active else None
        history = [res for res in reservations if res["id"] != active_id]
        self.res_table.clearSpans()
        self.res_table.setRowCount(max(1, len(history)))
        self.res_table.setMinimumHeight(58 + (78 * max(2, len(history))))

        if not history:
            item = QTableWidgetItem("Henüz geçmiş işlem yok.")
            item.setForeground(QColor(TEXT_MUTED))
            self.res_table.setItem(0, 0, item)
            self.res_table.setSpan(0, 0, 1, 6)
            self.res_table.setRowHeight(0, 78)
            return

        for row, res in enumerate(history):
            self.res_table.setRowHeight(row, 78)
            self._set_history_item(row, 0, reservation_code(res), bold=True)
            self.res_table.setCellWidget(row, 1, self._history_car_cell(res))
            self._set_history_item(row, 2, date_range_label(res["pickup_date"], res["dropoff_date"]))
            self._set_history_item(row, 3, money(res["total_amount"]), bold=True)
            self.res_table.setCellWidget(row, 4, self._status_badge(pretty(res["status"])))
            self.res_table.setCellWidget(row, 5, self._invoice_button(res))

    def _active_reservation(self, reservations: list[dict]) -> dict | None:
        active = [res for res in reservations if res["status"] == "Aktif"]
        if active:
            return active[0]
        confirmed = [res for res in reservations if res["status"] == "Onaylandi"]
        return confirmed[0] if confirmed else None

    def _render_active_tracker(self, reservation: dict | None) -> None:
        clear_layout(self.active_tracker_layout)
        self.active_reservation_id = reservation["id"] if reservation else None
        if reservation is None:
            empty = QVBoxLayout()
            empty.addStretch()
            empty.addWidget(title_label("Aktif sürüş bulunmuyor", "TrackerTitle"), alignment=Qt.AlignCenter)
            empty.addWidget(muted_label("Yeni bir rezervasyon oluşturduğunuzda sürüş takibiniz burada görünecek.", True), alignment=Qt.AlignCenter)
            browse = QPushButton("Filo & Rezervasyon")
            browse.setObjectName("TrackerPrimary")
            browse.setFixedWidth(190)
            browse.clicked.connect(lambda: self.switch_page("browse"))
            empty.addWidget(browse, alignment=Qt.AlignCenter)
            empty.addStretch()
            self.active_tracker_layout.addLayout(empty)
            repolish_widget_tree(self.active_tracker)
            return

        image_holder = QFrame()
        image_holder.setFixedSize(345, 345)
        car_image = CoverImageFrame(self.db.image_path(reservation["image_filename"]), 345)
        car_image.setObjectName("TrackerImage")
        car_image.setParent(image_holder)
        car_image.setGeometry(0, 0, 345, 345)
        status = QLabel("●  Yolda", image_holder)
        status.setObjectName("TrackerStatus")
        status.setStyleSheet(f"color: #FFFFFF; background: rgba(0,0,0,150); border: 1px solid rgba(255,255,255,22); border-radius: 16px; padding: 6px 14px; font-weight: 800;")
        status.adjustSize()
        status.move(14, 14)
        self.active_tracker_layout.addWidget(image_holder, 0, Qt.AlignVCenter)

        details = QVBoxLayout()
        details.setSpacing(8)
        details.addStretch(1)
        title = QLabel(reservation["car_model"])
        title.setObjectName("TrackerTitle")
        details.addWidget(title)
        dropoff_time = reservation.get("dropoff_time") or "10:00"
        subtitle = muted_label(
            f"Plaka: {reservation_plate(reservation)} | Kiralama Bitiş: {long_date(reservation['dropoff_date'])}, {dropoff_time}",
            True,
        )
        details.addWidget(subtitle)
        timeline = RentalTimeline(reservation["pickup_date"], reservation["dropoff_date"])
        details.addWidget(timeline)
        details.addStretch(2)
        self.active_tracker_layout.addLayout(details, 1)

        actions = QVBoxLayout()
        actions.setSpacing(14)
        actions.addStretch()
        extend = QPushButton("Süreyi Uzat")
        extend.setObjectName("TrackerPrimary")
        extend.setFixedSize(146, 52)
        extend.clicked.connect(self.extend_active_reservation)
        self.valet_button = QPushButton("Vale Çağır")
        self.valet_button.setObjectName("TrackerOutline")
        self.valet_button.setFixedSize(146, 52)
        self.valet_button.clicked.connect(self.call_valet_for_active_reservation)
        
        cancel_button = QPushButton("İptal Et")
        cancel_button.setObjectName("TrackerOutline")
        cancel_button.setStyleSheet("color: #EF4444; border: 1px solid rgba(239, 68, 68, 0.5);")
        cancel_button.setFixedSize(146, 52)
        cancel_button.clicked.connect(self.cancel_active_reservation)

        actions.addWidget(extend)
        actions.addWidget(self.valet_button)
        actions.addWidget(cancel_button)
        actions.addStretch()
        self.active_tracker_layout.addLayout(actions)
        repolish_widget_tree(self.active_tracker)

    def _set_history_item(self, row: int, column: int, text: str, bold: bool = False) -> None:
        item = QTableWidgetItem(text)
        item.setForeground(QColor("#FFFFFF"))
        item.setTextAlignment(Qt.AlignVCenter | Qt.AlignLeft)
        font = item.font()
        font.setPointSize(11)
        font.setBold(bold)
        item.setFont(font)
        self.res_table.setItem(row, column, item)

    def _history_car_cell(self, reservation: dict) -> QWidget:
        cell = QWidget()
        cell.setStyleSheet("background: transparent;")
        row = QHBoxLayout(cell)
        row.setContentsMargins(0, 0, 0, 0)
        row.setSpacing(12)
        thumb = CoverImageFrame(self.db.image_path(reservation["image_filename"]), 36)
        thumb.setObjectName("TrackerImage")
        thumb.setFixedSize(56, 36)
        row.addWidget(thumb)
        name = QLabel(
            {
                "Phantom R Coupe": "Phantom R",
                "Voltara E-Type": "Voltara E-Type",
                "Atlas Titan V8": "Atlas Titan V8",
            }.get(reservation["car_model"], reservation["car_model"])
        )
        name.setStyleSheet("font-size: 15px; font-weight: 800;")
        row.addWidget(name)
        row.addStretch()
        return cell

    def _status_badge(self, text: str) -> QWidget:
        cell = QWidget()
        cell.setStyleSheet("background: transparent;")
        layout = QHBoxLayout(cell)
        layout.setContentsMargins(0, 0, 0, 0)
        badge = QLabel(text)
        normalized = text.lower()
        if "iptal" in normalized:
            color, bg = DANGER, "rgba(239,68,68,38)"
        elif "onay" in normalized or "aktif" in normalized:
            color, bg = ACCENT, "rgba(226,185,97,38)"
        else:
            color, bg = SUCCESS, "rgba(16,185,129,38)"
        badge.setStyleSheet(
            f"background: {bg}; color: {color}; border: 1px solid {color}; "
            "border-radius: 10px; padding: 5px 12px; font-size: 11px; font-weight: 900;"
        )
        layout.addWidget(badge)
        layout.addStretch()
        return cell

    def _invoice_button(self, reservation: dict) -> QWidget:
        cell = QWidget()
        cell.setStyleSheet("background: transparent;")
        layout = QHBoxLayout(cell)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setAlignment(Qt.AlignCenter)
        button = QPushButton()
        button.setObjectName("IconOnly")
        button.setIcon(self.style().standardIcon(QStyle.SP_FileIcon))
        button.setFixedSize(34, 34)
        button.setToolTip("Fatura detayını göster")
        button.clicked.connect(lambda: self.toast("Fatura", f"{reservation_code(reservation)} faturası hazır. Tutar: {money(reservation['total_amount'])}"))
        layout.addWidget(button)
        
        if reservation["status"] in ("Onaylandi", "Aktif"):
            cancel_btn = QPushButton("×")
            cancel_btn.setObjectName("IconOnly")
            cancel_btn.setStyleSheet("color: #EF4444; font-size: 22px; padding-bottom: 2px;")
            cancel_btn.setFixedSize(34, 34)
            cancel_btn.setToolTip("Rezervasyonu İptal Et")
            cancel_btn.clicked.connect(lambda: self.cancel_table_reservation(reservation["id"]))
            layout.addWidget(cancel_btn)
            
        return cell

    def extend_active_reservation(self) -> None:
        reservation_id = getattr(self, "active_reservation_id", None)
        if not reservation_id:
            self.toast("Sürüşlerim", "Aktif bir kiralama bulunmuyor.")
            return
        try:
            updated = self.db.extend_reservation(reservation_id, extra_days=1)
        except ValueError as exc:
            if str(exc) == "CAR_NOT_AVAILABLE":
                self.toast("Süre Uzatılamadı", "Bu araç sonraki rezervasyon nedeniyle seçilen uzatma aralığında dolu.")
                return
            raise
        if not updated:
            self.toast("Sürüşlerim", "Rezervasyon bulunamadı.")
            return
        dropoff_time = updated.get("dropoff_time") or "10:00"
        self.toast("Uzatma Başarılı", f"Kiralama bitişiniz {long_date(updated['dropoff_date'])}, {dropoff_time} olarak güncellendi.")
        self.reload_reservations()

    def call_valet_for_active_reservation(self) -> None:
        reservation_id = getattr(self, "active_reservation_id", None)
        if not reservation_id:
            self.toast("Vale", "Aktif bir kiralama bulunmuyor.")
            return
        self.db.add_notification(
            self.user["id"],
            "Vale yolda",
            "Vale ekibimiz bulunduğunuz konuma yönlendirilmiştir. Tahmini varış 15 dakika.",
            "success",
        )
        if hasattr(self, "valet_button"):
            self.valet_button.setText("Vale Yolda")
            self.valet_button.setEnabled(False)
        self.toast("Vale Çağrıldı", "Vale ekibimiz bulunduğunuz konuma yönlendirilmiştir. Tahmini 15 dk.")

    def cancel_active_reservation(self) -> None:
        reservation_id = getattr(self, "active_reservation_id", None)
        if not reservation_id:
            return
        self.cancel_table_reservation(reservation_id)

    def cancel_table_reservation(self, reservation_id: int) -> None:
        reply = QMessageBox.question(
            self,
            "Rezervasyon İptali",
            "Bu rezervasyonu iptal etmek istediğinize emin misiniz?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            success = self.db.cancel_reservation(reservation_id, self.user["id"])
            if success:
                self.toast("İptal Başarılı", "Rezervasyonunuz başarıyla iptal edildi.")
                self.reload_reservations()
                self.reload_browse()
            else:
                self.toast("Hata", "Rezervasyon durumu iptale uygun değil.")

    def download_reservation_history(self) -> None:
        reservations = self.db.list_reservations(self.user["id"])
        target = self.assets_dir.parent / "sizcar_gecmis_islemler.csv"
        lines = ["Rezervasyon ID,Araç,Tarih Aralığı,Tutar,Durum"]
        for res in reservations:
            lines.append(
                ",".join(
                    [
                        reservation_code(res),
                        res["car_model"],
                        date_range_label(res["pickup_date"], res["dropoff_date"]),
                        money(res["total_amount"]),
                        pretty(res["status"]),
                    ]
                )
            )
        target.write_text("\n".join(lines), encoding="utf-8")
        self.toast("Geçmiş İndirildi", f"Geçmiş işlemler kaydedildi: {target.name}")

    def reload_campaigns(self) -> None:
        if not hasattr(self, "campaign_content"):
            return
        clear_layout(self.campaign_content)
        campaigns = self.db.list_campaigns_for_user(self.user["id"])
        if not campaigns:
            empty = card_frame("CampaignCard")
            layout = QVBoxLayout(empty)
            layout.setContentsMargins(42, 42, 42, 42)
            layout.addWidget(title_label("Size özel aktif ayrıcalık bulunmuyor.", "SectionTitle"))
            layout.addWidget(muted_label("Yeni kampanyalar yayınlandığında bu sayfada anında görüntülenir.", False))
            self.campaign_content.addWidget(empty)
            self.campaign_content.addStretch()
            if hasattr(self, "pages"):
                repolish_widget_tree(self.pages["campaigns"])
            return

        self.campaign_content.addWidget(self._campaign_hero_card(campaigns[0]))

        for start in range(1, len(campaigns), 2):
            bottom = QHBoxLayout()
            bottom.setSpacing(28)
            for index, campaign in enumerate(campaigns[start : start + 2]):
                bottom.addWidget(
                    self._campaign_small_card(
                        campaign,
                        icon="♛" if int(campaign.get("discount_percent") or 0) else "⌁",
                        button_text="Kullan" if int(campaign.get("discount_percent") or 0) else "Detaylar",
                        gold=(start + index) % 2 == 0,
                    )
                )
            if bottom.count() == 1:
                bottom.addStretch()
            self.campaign_content.addLayout(bottom)
        self.campaign_content.addStretch()
        if hasattr(self, "pages"):
            repolish_widget_tree(self.pages["campaigns"])

    def _campaign_match(self, campaigns: list[dict], needle: str) -> dict | None:
        lowered = needle.lower()
        for campaign in campaigns:
            haystack = f"{campaign['title']} {campaign['description']}".lower()
            if lowered in haystack:
                return campaign
        return None

    def _campaign_hero_card(self, campaign: dict) -> QWidget:
        hero = CampaignHeroFrame(self.assets_dir / "luxury_sports_car_1777911121566.png")
        layout = QVBoxLayout(hero)
        layout.setContentsMargins(48, 46, 48, 46)
        layout.setSpacing(16)

        title = QLabel(self._campaign_title(campaign["title"]))
        title.setObjectName("CampaignHeroTitle")
        title.setWordWrap(True)
        title.setMaximumWidth(560)
        layout.addWidget(title)
        desc = QLabel(self._campaign_text(campaign["description"]))
        desc.setObjectName("CampaignDesc")
        desc.setWordWrap(True)
        desc.setMaximumWidth(600)
        layout.addWidget(desc)
        countdown = QHBoxLayout()
        countdown.setSpacing(14)
        countdown.addWidget(self._countdown_box("02", "GÜN"))
        countdown.addWidget(self._countdown_box("14", "SAAT"))
        countdown.addStretch()
        layout.addLayout(countdown)
        meta = QLabel(self._campaign_meta(campaign))
        meta.setStyleSheet(f"color:{ACCENT}; font-size:14px; font-weight:900; background:transparent;")
        layout.addWidget(meta)
        claim = QPushButton("Kodu Al")
        claim.setObjectName("CampaignWhite")
        claim.setFixedSize(120, 52)
        claim.clicked.connect(lambda: self.claim_campaign(campaign, claim))
        layout.addWidget(claim, alignment=Qt.AlignLeft)
        layout.addStretch()
        return hero

    def _campaign_small_card(self, campaign: dict, icon: str, button_text: str, gold: bool = False) -> QWidget:
        card = card_frame("CampaignGoldCard" if gold else "CampaignCard")
        card.setMinimumHeight(270)
        layout = QVBoxLayout(card)
        layout.setContentsMargins(46, 42, 46, 32)
        layout.setSpacing(14)
        icon_label = QLabel(icon)
        icon_label.setObjectName("CampaignGoldIcon" if gold else "CampaignIcon")
        icon_label.setFixedSize(56, 56)
        icon_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(icon_label)
        layout.addStretch()
        title = QLabel(self._campaign_title(campaign["title"]))
        title.setObjectName("CampaignCardTitle")
        title.setWordWrap(True)
        layout.addWidget(title)
        meta = QLabel(self._campaign_meta(campaign))
        meta.setStyleSheet(f"color:{ACCENT}; font-size:13px; font-weight:900; background:transparent;")
        layout.addWidget(meta)
        desc = QLabel(self._campaign_text(campaign["description"]))
        desc.setObjectName("CampaignSmallDesc")
        desc.setWordWrap(True)
        layout.addWidget(desc)
        action = QPushButton(button_text)
        action.setObjectName("CampaignOutline")
        action.setFixedHeight(48)
        action.clicked.connect(lambda: self.claim_campaign(campaign, action))
        layout.addWidget(action)
        return card

    def _countdown_box(self, value: str, label: str) -> QWidget:
        box = QFrame()
        box.setObjectName("CountdownBox")
        box.setFixedSize(76, 82)
        layout = QVBoxLayout(box)
        layout.setContentsMargins(0, 8, 0, 8)
        layout.setSpacing(2)
        number = QLabel(value)
        number.setObjectName("CountdownNumber")
        number.setAlignment(Qt.AlignCenter)
        caption = QLabel(label)
        caption.setObjectName("CountdownLabel")
        caption.setAlignment(Qt.AlignCenter)
        layout.addWidget(number)
        layout.addWidget(caption)
        return box

    def _campaign_text(self, text: str) -> str:
        return (
            text.replace("haftasonu", "haftasonu")
            .replace("arac", "araç")
            .replace("araciniz", "aracınız")
            .replace("kiralayin", "kiralayın")
            .replace("yararlanin", "yararlanın")
            .replace("gun", "gün")
            .replace("VIP havalimani", "VIP havalimanı")
            .replace("transferi bizden", "transferi bizden")
            .replace("kiralamanizda", "kiralamanızda")
            .replace("ust segmente", "üst segmente")
            .replace("ucretsiz gecis yapin", "ücretsiz geçiş yapın")
        )

    def _campaign_badge_text(self, campaign: dict) -> str:
        discount = int(campaign.get("discount_percent") or 0)
        if discount:
            return f"%{discount} İNDİRİM"
        return "SIZCAR AYRICALIK"

    def _campaign_meta(self, campaign: dict) -> str:
        category = str(campaign.get("category") or "Tum Araclar")
        target = pretty(str(campaign.get("target") or "Tum Musteriler"))
        category_label = "Tüm Araçlar" if category == "Tum Araclar" else pretty(category)
        return f"{category_label} • {target} • {campaign_period_label(campaign)} • Kod: {campaign['code']}"

    def _campaign_title(self, text: str) -> str:
        return (
            text.replace("Araclarda", "Araçlarda")
            .replace("Indirim", "İndirim")
            .replace("Ucretsiz", "Ücretsiz")
            .replace("Havalimani", "Havalimanı")
        )

    def claim_campaign(self, campaign: dict, button: QPushButton | None = None) -> None:
        code = self.db.claim_campaign(self.user["id"], campaign["id"])
        if not code:
            self.toast("Kampanya", "Bu kampanya artık aktif değil.")
            return
        QApplication.clipboard().setText(code)
        if button:
            button.setText(f"✓ {code}")
            button.setEnabled(False)
            button.setStyleSheet("background: #047857; color: #FFFFFF; border-radius: 12px; font-weight: 900;")
        self.toast("Kampanya", f"İndirim kodunuz panoya kopyalandı: {code}")

    def save_profile(self) -> None:
        full_name = f"{self.profile_name.text()} {self.profile_surname.text()}".strip()
        self.db.update_profile(self.user["id"], full_name, self.profile_phone.text(), self.profile_address.text())
        self.user = self.db.get_user(self.user["id"])
        if hasattr(self, "profile_display_name"):
            self.profile_display_name.setText(self.user["full_name"])
        if hasattr(self, "profile_member_label"):
            self.profile_member_label.setText(pretty(self.user["member_status"]))
        self.toast("Profil Güncellendi", "Kişisel bilgileriniz kayıt altına alındı.")

    def save_profile_documents(self) -> None:
        self.user = self.db.get_user(self.user["id"])
        if self.db.has_verified_documents(self.user["id"]):
            self._sync_document_input_state()
            self.toast("Belgeler Doğrulandı", "Kimlik ve ehliyet bilgileriniz kilitli; değişiklik için concierge desteğine başvurun.")
            return
        identity_no = self.identity_no.text().strip()
        license_no = self.license_no.text().strip()
        if not self.db.update_user_documents(self.user["id"], identity_no, license_no):
            if not self.db.is_valid_identity_no(identity_no):
                self.identity_no.setFocus()
            else:
                self.license_no.setFocus()
            self.toast("Belge Bilgileri", "TC 11 rakam, ehliyet no 6 rakam olmalı. Demo sayı kullanabilirsiniz.")
            return
        self.user = self.db.get_user(self.user["id"])
        self.identity_no.setText(self.user.get("identity_no", ""))
        self.license_no.setText(self.user.get("license_no", ""))
        self._sync_document_input_state()
        self.reload_profile_documents()
        self.toast("Belgeler Kaydedildi", "Kimlik ve ehliyet bilgileriniz doğrulanıp kaydedildi.")

    def reload_chat(self) -> None:
        if not hasattr(self, "chat_messages_layout"):
            return
        clear_layout(self.chat_messages_layout)
        self.chat_messages_layout.addWidget(
            self._chat_message_bubble(self._support_greeting(), "received", datetime.now().strftime("%H:%M"))
        )
        session_ids = getattr(self, "support_session_message_ids", set())
        for msg in self.db.list_support_messages(self.user["id"]):
            if msg["id"] not in session_ids:
                continue
            created_at = msg.get("created_at", "")
            time_text = created_at[11:16] if len(created_at) >= 16 else datetime.now().strftime("%H:%M")
            self.chat_messages_layout.addWidget(self._chat_message_bubble(msg["message"], msg["sender"], time_text))
        self.chat_messages_layout.addStretch()
        QTimer.singleShot(0, lambda: self.chat_scroll.verticalScrollBar().setValue(self.chat_scroll.verticalScrollBar().maximum()))

    def send_support_message(self) -> None:
        text = self.chat_input.text().strip()
        if not text:
            return
        sent_id = self.db.add_support_message(self.user["id"], "sent", text)
        reply_id = self.db.add_support_message(
            self.user["id"],
            "received",
            "Talebiniz alındı. Concierge ekibimiz kısa süre içinde sizinle iletişime geçecek.",
        )
        self.support_session_message_ids.update({sent_id, reply_id})
        self.chat_input.clear()
        self.reload_chat()

    def _support_greeting(self) -> str:
        first_name = (self.user.get("full_name") or "Misafir").split()[0]
        return f"Merhaba {first_name} Bey, SIZCAR Elite Concierge hattına hoş geldiniz. Size nasıl yardımcı olabiliriz?"

    def _chat_message_bubble(self, text: str, sender: str, time_text: str) -> QWidget:
        row = QWidget()
        row.setStyleSheet("background: transparent;")
        row_layout = QHBoxLayout(row)
        row_layout.setContentsMargins(0, 0, 0, 0)
        is_sent = sender == "sent"
        if is_sent:
            row_layout.addStretch()
        bubble = QFrame()
        bubble.setObjectName("MessageSent" if is_sent else "MessageReceived")
        bubble.setAttribute(Qt.WA_StyledBackground, True)
        bubble.setStyleSheet(
            f"""
            QFrame {{
                background: {ACCENT if is_sent else 'rgba(255,255,255,18)'};
                border-radius: 16px;
                border-bottom-{'right' if is_sent else 'left'}-radius: 4px;
            }}
            """
        )
        bubble.setMaximumWidth(350)
        bubble_layout = QVBoxLayout(bubble)
        bubble_layout.setContentsMargins(16, 12, 16, 10)
        bubble_layout.setSpacing(6)
        label = QLabel(text)
        label.setObjectName("MessageSentText" if is_sent else "MessageReceivedText")
        label.setStyleSheet(f"color: {'#050505' if is_sent else '#FFFFFF'}; font-size: 14px; background: transparent;")
        label.setWordWrap(True)
        bubble_layout.addWidget(label)
        time_label = QLabel(time_text)
        time_label.setObjectName("MessageSentTime" if is_sent else "MessageTime")
        time_label.setStyleSheet(f"color: {'rgba(0,0,0,140)' if is_sent else 'rgba(255,255,255,120)'}; font-size: 10px; background: transparent;")
        time_label.setAlignment(Qt.AlignRight)
        bubble_layout.addWidget(time_label)
        row_layout.addWidget(bubble)
        if not is_sent:
            row_layout.addStretch()
        return row

    def open_car_detail(self, car: dict) -> None:
        self._run_modal_flow(lambda: CarDetailDialog(self, self.db, car, self.open_booking).exec_())

    def open_booking(self, car: dict) -> None:
        if not self._ensure_documents_before_rental():
            return
        result = self._run_modal_flow(lambda: WebBookingDialog(self, self.db, self.user, car).exec_())
        if result:
            self.reload_browse()
            self.reload_reservations()

    def _run_modal_flow(self, callback: Callable[[], int]) -> int:
        was_running = hasattr(self, "carousel_timer") and self.carousel_timer.isActive()
        self.modal_flow_open = True
        if was_running:
            self.carousel_timer.stop()
        try:
            return callback()
        finally:
            self.modal_flow_open = False
            self.home_carousel_animating = False
            if hasattr(self, "home_grid_widget"):
                self.home_grid_widget.setGraphicsEffect(None)
            if was_running:
                self.carousel_timer.start(7000)

    def _ensure_documents_before_rental(self) -> bool:
        self.user = self.db.get_user(self.user["id"])
        if self.db.has_verified_documents(self.user["id"]):
            return True
        self.toast("Belge Doğrulaması Gerekli", "Araç kiralamadan önce TC kimlik ve ehliyet bilgilerinizi doğrulamalısınız.")
        self.switch_page("profile")
        self.set_profile_tab(2)
        QTimer.singleShot(120, self._focus_missing_document_field)
        return False

    def _focus_missing_document_field(self) -> None:
        if not hasattr(self, "identity_no"):
            return
        if not self.db.is_valid_identity_no(self.identity_no.text().strip()):
            self.identity_no.setFocus()
            return
        self.license_no.setFocus()


class AdminCarDialog(QDialog):
    CATEGORIES = ["Super Sport", "Luks SUV", "Executive Sedan", "Elektrik"]
    FUELS = ["Benzin", "Dizel", "Elektrik", "Hibrit"]
    TRANSMISSIONS = ["Otomatik", "Manuel"]
    STATUSES = ["Musait", "Kirada", "Bakimda"]

    def __init__(self, parent: QWidget, assets_dir: Path, car: dict | None = None) -> None:
        super().__init__(parent)
        self.assets_dir = assets_dir
        self.car = car
        self.selected_source: Path | None = None
        self.image_filename = str(car.get("image_filename")) if car else "luxury_sports_car_1777911121566.png"
        self.setWindowFlags(Qt.Dialog | Qt.FramelessWindowHint)
        self.setModal(True)
        self.setFixedSize(760, 720)
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setStyleSheet(APP_QSS)

        root = QVBoxLayout(self)
        root.setContentsMargins(22, 22, 22, 22)
        root.setSpacing(16)

        panel = card_frame("AdminModal")
        root.addWidget(panel)
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(24, 22, 24, 24)
        layout.setSpacing(18)

        header = QHBoxLayout()
        title = QLabel("Araç Kaydı" if car is None else "Araç Bilgilerini Güncelle")
        title.setObjectName("AdminSubheading")
        close = QPushButton("×")
        close.setObjectName("AdminIcon")
        close.setFixedSize(44, 44)
        close.clicked.connect(self.reject)
        header.addWidget(title)
        header.addStretch()
        header.addWidget(close)
        layout.addLayout(header)

        body = QHBoxLayout()
        body.setSpacing(20)
        layout.addLayout(body, 1)

        image_panel = card_frame("AdminPanel")
        image_panel.setFixedWidth(260)
        image_layout = QVBoxLayout(image_panel)
        image_layout.setContentsMargins(16, 16, 16, 16)
        image_layout.setSpacing(12)
        self.preview = QLabel()
        self.preview.setFixedSize(228, 170)
        self.preview.setAlignment(Qt.AlignCenter)
        self.preview.setStyleSheet("background:#050507; border:1px solid rgba(255,255,255,18); border-radius:14px;")
        image_layout.addWidget(self.preview)
        choose = QPushButton("Görsel Seç")
        choose.setObjectName("AdminGhost")
        choose.clicked.connect(self.choose_image)
        image_layout.addWidget(choose)
        hint = muted_label("Seçilen görsel assets/uploads altına kopyalanır ve müşteri tarafında otomatik görünür.", True)
        image_layout.addWidget(hint)
        image_layout.addStretch()
        body.addWidget(image_panel)

        form_panel = QWidget()
        form = QGridLayout(form_panel)
        form.setContentsMargins(0, 0, 0, 0)
        form.setHorizontalSpacing(14)
        form.setVerticalSpacing(12)
        body.addWidget(form_panel, 1)

        self.brand = self._line("SIZCAR MOTORS")
        self.model = self._line()
        self.category = self._combo(self.CATEGORIES)
        self.year = self._line("2026")
        self.transmission = self._combo(self.TRANSMISSIONS)
        self.fuel = self._combo(self.FUELS)
        self.seats = self._line("4")
        self.daily_price = self._line("12000")
        self.status = self._combo(self.STATUSES)
        self.top_speed = self._line("300 km/s")
        self.acceleration = self._line("4.0s")
        self.engine = self._line("Premium Motor")
        self.featured = QCheckBox("Ana sayfada öne çıkar")

        self._add_field(form, 0, 0, "MARKA", self.brand)
        self._add_field(form, 0, 1, "MODEL", self.model)
        self._add_field(form, 1, 0, "KATEGORİ", self.category)
        self._add_field(form, 1, 1, "YIL", self.year)
        self._add_field(form, 2, 0, "VİTES", self.transmission)
        self._add_field(form, 2, 1, "YAKIT", self.fuel)
        self._add_field(form, 3, 0, "KOLTUK", self.seats)
        self._add_field(form, 3, 1, "GÜNLÜK ÜCRET", self.daily_price)
        self._add_field(form, 4, 0, "DURUM", self.status)
        self._add_field(form, 4, 1, "MAKSİMUM HIZ", self.top_speed)
        self._add_field(form, 5, 0, "HIZLANMA", self.acceleration)
        self._add_field(form, 5, 1, "MOTOR", self.engine)
        form.addWidget(self.featured, 6, 0, 1, 2)

        footer = QHBoxLayout()
        footer.addStretch()
        cancel = QPushButton("Vazgeç")
        cancel.setObjectName("AdminGhost")
        cancel.clicked.connect(self.reject)
        save = QPushButton("Kaydet")
        save.setObjectName("AdminGreen")
        save.clicked.connect(self.accept)
        footer.addWidget(cancel)
        footer.addWidget(save)
        layout.addLayout(footer)

        if car:
            self._load_car(car)
        self._refresh_preview()
        self._payload_cache: dict | None = None

    def _line(self, text: str = "") -> QLineEdit:
        line = QLineEdit(text)
        line.setMinimumHeight(44)
        return line

    def _combo(self, values: list[str]) -> QComboBox:
        combo = QComboBox()
        combo.addItems(values)
        combo.setMinimumHeight(44)
        return combo

    def _add_field(self, grid: QGridLayout, row: int, col: int, label_text: str, widget: QWidget) -> None:
        box = QVBoxLayout()
        box.setSpacing(6)
        label = muted_label(label_text, True)
        box.addWidget(label)
        box.addWidget(widget)
        holder = QWidget()
        holder.setLayout(box)
        grid.addWidget(holder, row, col)

    def _load_car(self, car: dict) -> None:
        self.brand.setText(str(car.get("brand", "")))
        self.model.setText(str(car.get("model", "")))
        self._set_combo(self.category, str(car.get("category", "")))
        self.year.setText(str(car.get("year", 2026)))
        self._set_combo(self.transmission, str(car.get("transmission", "Otomatik")))
        self._set_combo(self.fuel, str(car.get("fuel", "Benzin")))
        self.seats.setText(str(car.get("seats", 4)))
        self.daily_price.setText(str(car.get("daily_price", 12000)))
        self._set_combo(self.status, str(car.get("status", "Musait")))
        self.top_speed.setText(str(car.get("top_speed", "300 km/s")))
        self.acceleration.setText(str(car.get("acceleration", "4.0s")))
        self.engine.setText(str(car.get("engine", "Premium Motor")))
        self.featured.setChecked(bool(car.get("featured")))

    def _set_combo(self, combo: QComboBox, value: str) -> None:
        index = combo.findText(value)
        if index < 0:
            combo.addItem(value)
            index = combo.findText(value)
        combo.setCurrentIndex(max(0, index))

    def choose_image(self) -> None:
        path, _ = QFileDialog.getOpenFileName(
            self,
            "Araç Görseli Seç",
            str(self.assets_dir),
            "Görseller (*.png *.jpg *.jpeg *.webp *.bmp)",
        )
        if path:
            self.selected_source = Path(path)
            self._refresh_preview(self.selected_source)

    def _refresh_preview(self, source: Path | None = None) -> None:
        path = source or self.assets_dir / self.image_filename
        pixmap = QPixmap(str(path)) if path.exists() else QPixmap()
        if pixmap.isNull():
            self.preview.setText("SIZCAR")
            return
        self.preview.setPixmap(pixmap.scaled(self.preview.size(), Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation))

    def _copy_selected_image(self) -> str:
        if self.selected_source is None:
            return self.image_filename
        uploads = self.assets_dir / "uploads"
        uploads.mkdir(parents=True, exist_ok=True)
        suffix = self.selected_source.suffix.lower() if self.selected_source.suffix else ".png"
        stem = "".join(ch.lower() if ch.isalnum() else "-" for ch in self.selected_source.stem).strip("-") or "car"
        filename = f"{datetime.now().strftime('%Y%m%d%H%M%S')}-{stem}{suffix}"
        destination = uploads / filename
        shutil.copy2(self.selected_source, destination)
        return f"uploads/{filename}"

    def payload(self) -> dict:
        if self._payload_cache is not None:
            return self._payload_cache
        model = self.model.text().strip()
        brand = self.brand.text().strip() or "SIZCAR MOTORS"
        if not model:
            raise ValueError("Araç modeli zorunludur.")
        try:
            year = int(self.year.text())
            seats = int(self.seats.text())
            price = int(self.daily_price.text())
        except ValueError as exc:
            raise ValueError("Yıl, koltuk ve günlük ücret sayısal olmalıdır.") from exc
        return {
            "brand": brand,
            "model": model,
            "category": self.category.currentText(),
            "year": year,
            "transmission": self.transmission.currentText(),
            "fuel": self.fuel.currentText(),
            "seats": max(1, seats),
            "daily_price": max(0, price),
            "image_filename": self._copy_selected_image(),
            "status": self.status.currentText(),
            "top_speed": self.top_speed.text().strip() or "300 km/s",
            "acceleration": self.acceleration.text().strip() or "4.0s",
            "engine": self.engine.text().strip() or "Premium Motor",
            "featured": int(self.featured.isChecked()),
        }

    def accept(self) -> None:  # noqa: D401, N802 - Qt naming
        try:
            self._payload_cache = self.payload()
        except ValueError as exc:
            QMessageBox.warning(self, "Eksik Bilgi", str(exc))
            return
        super().accept()


class AdminApp(QWidget):
    def __init__(self, db: DatabaseManager, user: dict, assets_dir: Path, logout: Callable[[], None]) -> None:
        super().__init__()
        self.setStyleSheet(APP_QSS)
        self.db = db
        self.user = user
        self.assets_dir = assets_dir
        self.logout = logout
        self.nav_buttons: dict[str, QPushButton] = {}
        self.current_page = "dashboard"
        root = QHBoxLayout(self)
        root.setContentsMargins(16, 16, 16, 16)
        root.setSpacing(16)
        root.addWidget(self._sidebar())
        root.addWidget(self._workspace(), 1)
        self.switch_page("dashboard")
        repolish_widget_tree(self)

    def _sidebar(self) -> QWidget:
        side = card_frame("AdminSidebar")
        side.setFixedWidth(300)
        layout = QVBoxLayout(side)
        layout.setContentsMargins(24, 28, 24, 24)
        layout.setSpacing(10)

        brand_row = QHBoxLayout()
        shield = QLabel("♜")
        shield.setAlignment(Qt.AlignCenter)
        shield.setFixedSize(42, 42)
        shield.setStyleSheet(
            f"color:{ADMIN_GREEN}; background:rgba(76,175,80,24); border:1px solid rgba(76,175,80,90); border-radius:12px; font-size:22px;"
        )
        brand = QLabel("SIZCAR\nADMIN")
        brand.setObjectName("Brand")
        brand.setStyleSheet("font-size:25px; line-height:26px;")
        brand_row.addWidget(shield)
        brand_row.addWidget(brand)
        brand_row.addStretch()
        layout.addLayout(brand_row)
        layout.addSpacing(32)
        layout.addWidget(muted_label("YÖNETİM PANELİ", True))
        for key, text, icon in [
            ("dashboard", "▦  Dashboard", "dashboard"),
            ("fleet", "▰  Araç Yönetimi", "fleet"),
            ("users", "●  Kullanıcılar & Yetkiler", "users"),
            ("campaigns", "◄  Kampanya Oluştur", "campaigns"),
        ]:
            btn = QPushButton(text)
            btn.setObjectName("AdminNav")
            btn.setCheckable(True)
            btn.setMinimumHeight(56)
            btn.clicked.connect(lambda _, k=key: self.switch_page(k))
            self.nav_buttons[key] = btn
            layout.addWidget(btn)
        layout.addStretch()

        user_card = card_frame("UserMini")
        user_card.setStyleSheet("QFrame#UserMini { border-top-color: rgba(76,175,80,55); }")
        user_layout = QHBoxLayout(user_card)
        user_layout.setContentsMargins(14, 12, 14, 12)
        info = QVBoxLayout()
        name = QLabel("Sistem Yöneticisi")
        name.setStyleSheet("font-weight:900;")
        status = QLabel("Super Admin")
        status.setStyleSheet(f"color:{ADMIN_GREEN}; font-size:12px;")
        info.addWidget(name)
        info.addWidget(status)
        out = QPushButton("↪")
        out.setObjectName("AdminIcon")
        out.setFixedSize(42, 42)
        out.setToolTip("Çıkış Yap")
        out.clicked.connect(self.logout)
        user_layout.addLayout(info)
        user_layout.addStretch()
        user_layout.addWidget(out)
        layout.addWidget(user_card)
        return side

    def _workspace(self) -> QWidget:
        workspace = card_frame("AdminWorkspace")
        layout = QVBoxLayout(workspace)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        self.title = QLabel("Dashboard")
        self.title.setObjectName("AdminHeading")
        topbar = QWidget()
        topbar.setFixedHeight(84)
        topbar_layout = QHBoxLayout(topbar)
        topbar_layout.setContentsMargins(36, 12, 36, 12)
        topbar_layout.addWidget(self.title)
        topbar_layout.addStretch()
        self.notif_btn = QPushButton("♧")
        self.notif_btn.setObjectName("AdminIcon")
        self.notif_btn.setFixedSize(48, 48)
        self.notif_btn.setToolTip("Bildirimler")
        self.notif_btn.clicked.connect(self.show_notifications)
        topbar_layout.addWidget(self.notif_btn)
        layout.addWidget(topbar)
        self.stack = QStackedWidget()
        self.pages = {
            "dashboard": self._dashboard_view(),
            "fleet": self._fleet_view(),
            "users": self._users_view(),
            "campaigns": self._admin_campaigns_view(),
        }
        for page in self.pages.values():
            self.stack.addWidget(page)
        layout.addWidget(self.stack, 1)
        return workspace

    def _page_shell(self) -> tuple[QScrollArea, QVBoxLayout]:
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setContentsMargins(36, 34, 36, 36)
        layout.setSpacing(20)
        scroll.setWidget(content)
        return scroll, layout

    def _dashboard_view(self) -> QWidget:
        page = QWidget()
        page.setStyleSheet("background: transparent;")
        layout = QVBoxLayout(page)
        layout.setContentsMargins(36, 34, 36, 36)
        layout.setSpacing(20)
        self.stats_row = QHBoxLayout()
        self.stats_row.setSpacing(22)
        layout.addLayout(self.stats_row)
        self.operations_panel = card_frame("AdminPanel")
        self.operations_panel.setMinimumHeight(324)
        self.operations_layout = QVBoxLayout(self.operations_panel)
        self.operations_layout.setContentsMargins(28, 26, 28, 22)
        self.operations_layout.setSpacing(0)
        layout.addWidget(self.operations_panel)
        layout.addStretch()
        self.reload_dashboard()
        return page

    def _fleet_view(self) -> QWidget:
        page = QWidget()
        page.setStyleSheet("background: transparent;")
        layout = QVBoxLayout(page)
        layout.setContentsMargins(36, 34, 36, 36)
        layout.setSpacing(26)

        head = QHBoxLayout()
        head.setContentsMargins(0, 0, 0, 0)
        head.setSpacing(16)
        title_col = QVBoxLayout()
        title_col.setSpacing(4)
        title = QLabel("Filo Yönetimi")
        title.setObjectName("AdminFleetTitle")
        subtitle = self._muted("Sistemdeki araçların durumunu yönetin.")
        subtitle.setStyleSheet(f"color:{TEXT_MUTED}; font-size:15px;")
        title_col.addWidget(title)
        title_col.addWidget(subtitle)
        head.addLayout(title_col)
        head.addStretch()
        add = QPushButton("+  Yeni Araç Ekle")
        add.setObjectName("AdminAddCar")
        add.setFixedSize(206, 54)
        add.setCursor(Qt.PointingHandCursor)
        add.setStyleSheet(
            f"background:{BUTTON_GOLD}; color:#FFFFFF; border:1px solid rgba(255,255,255,35); "
            "border-radius:14px; font-size:15px; font-weight:900;"
        )
        add.clicked.connect(self.add_car_dialog)
        head.addWidget(add)
        layout.addLayout(head)

        self.fleet_table = card_frame("AdminTable")
        self.fleet_table.setMinimumHeight(190)
        self.fleet_table.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.fleet_table_layout = QVBoxLayout(self.fleet_table)
        self.fleet_table_layout.setContentsMargins(0, 0, 0, 0)
        self.fleet_table_layout.setSpacing(0)
        layout.addWidget(self.fleet_table)
        layout.addStretch()
        self.reload_fleet()
        return page

    def _users_view(self) -> QWidget:
        page = QWidget()
        page.setStyleSheet("background: transparent;")
        layout = QVBoxLayout(page)
        layout.setContentsMargins(36, 36, 36, 36)
        layout.setSpacing(22)
        layout.addWidget(self._heading("Kullanıcı Yönetimi & Yetkiler"))
        self.users_table = card_frame("AdminTable")
        self.users_table.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.users_table_layout = QVBoxLayout(self.users_table)
        self.users_table_layout.setContentsMargins(0, 0, 0, 0)
        self.users_table_layout.setSpacing(0)
        layout.addWidget(self.users_table)
        layout.addStretch()
        self.reload_users()
        return page

    def _admin_campaigns_view(self) -> QWidget:
        scroll, root = self._page_shell()
        grid = QHBoxLayout()
        grid.setSpacing(22)
        root.addLayout(grid)
        form = card_frame("AdminPanel")
        f_layout = QVBoxLayout(form)
        f_layout.setContentsMargins(28, 26, 28, 26)
        f_layout.setSpacing(14)
        title = self._heading("✦ Yeni Kampanya Kur")
        title.setStyleSheet(f"font-size:22px; color:{ACCENT};")
        f_layout.addWidget(title)
        f_layout.addWidget(self._muted("Kampanyayı yayınladığınız anda hedef müşterilere bildirim gönderilir."))
        self.campaign_title = QLineEdit()
        self.campaign_desc = QLineEdit()
        self.campaign_target = QComboBox()
        self.campaign_target.addItems(["Tüm Müşteriler", "Sadece Elite Üyeler"])
        self.campaign_category = QComboBox()
        self.campaign_category.addItems(["Tüm Araçlar", "Super Sport", "Luks SUV", "Executive Sedan", "Elektrik"])
        self.campaign_discount = QSlider(Qt.Horizontal)
        self.campaign_discount.setRange(0, 60)
        self.campaign_discount.setSingleStep(5)
        self.campaign_discount.setPageStep(5)
        self.campaign_discount.setValue(20)
        self.campaign_discount_label = QLabel("%20 indirim")
        self.campaign_discount_label.setStyleSheet(f"color:{ACCENT}; font-size:18px; font-weight:900;")
        self.campaign_discount.valueChanged.connect(self._sync_campaign_discount_label)
        self._add_form_block(f_layout, "KAMPANYA ADI", self.campaign_title, "Örn: Hafta Sonu Elite Fırsatı")
        self._add_form_block(f_layout, "AÇIKLAMA / İNDİRİM DETAYI", self.campaign_desc, "Örn: Tüm SUV araçlarda %20 indirim")
        self._add_form_block(f_layout, "HEDEF KİTLE", self.campaign_target)
        self._add_form_block(f_layout, "ARAÇ KATEGORİSİ", self.campaign_category)
        f_layout.addWidget(self._muted("KAMPANYA SÜRESİ"))
        date_row = QHBoxLayout()
        date_row.setSpacing(12)
        self.campaign_start = DatePickerButton(QDate.currentDate())
        self.campaign_end = DatePickerButton(QDate.currentDate().addDays(7))
        for picker in (self.campaign_start, self.campaign_end):
            picker.setObjectName("AdminCampaignDate")
            picker.setMinimumHeight(28)
        self.campaign_start.dateChanged.connect(self._sync_campaign_date_range)
        self.campaign_end.dateChanged.connect(self._sync_campaign_date_range)
        date_row.addWidget(self._campaign_date_box("BAŞLANGIÇ", self.campaign_start), 1)
        date_row.addWidget(self._campaign_date_box("BİTİŞ", self.campaign_end), 1)
        f_layout.addLayout(date_row)
        f_layout.addWidget(self._muted("İNDİRİM ORANI"))
        discount_row = QHBoxLayout()
        discount_row.addWidget(self.campaign_discount, 1)
        discount_row.addWidget(self.campaign_discount_label)
        f_layout.addLayout(discount_row)
        quick_row = QHBoxLayout()
        quick_row.setSpacing(8)
        for value in (0, 10, 15, 20, 30):
            btn = QPushButton(f"%{value}")
            btn.setObjectName("AdminGhost")
            btn.clicked.connect(lambda _, val=value: self.campaign_discount.setValue(val))
            quick_row.addWidget(btn)
        f_layout.addLayout(quick_row)
        create = QPushButton("Kampanyayı Yayınla")
        create.setObjectName("AdminGreen")
        create.setMinimumHeight(50)
        create.clicked.connect(self.create_campaign)
        f_layout.addWidget(create)
        f_layout.addStretch()
        grid.addWidget(form, 1)

        list_box = card_frame("AdminPanel")
        l_layout = QVBoxLayout(list_box)
        l_layout.setContentsMargins(28, 26, 28, 26)
        l_layout.setSpacing(16)
        l_layout.addWidget(self._heading("Aktif Kampanyalar"))
        self.admin_campaign_list = QVBoxLayout()
        self.admin_campaign_list.setSpacing(12)
        l_layout.addLayout(self.admin_campaign_list)
        l_layout.addStretch()
        grid.addWidget(list_box, 1)
        self.reload_admin_campaigns()
        return scroll

    def switch_page(self, key: str) -> None:
        self.current_page = key
        for nav_key, btn in self.nav_buttons.items():
            btn.setChecked(nav_key == key)
        self.stack.setCurrentWidget(self.pages[key])
        self.title.setText({"dashboard": "Dashboard", "fleet": "Araç Yönetimi", "users": "Kullanıcılar & Yetkiler", "campaigns": "Kampanya Oluştur"}[key])
        if key == "dashboard":
            self.reload_dashboard()
        elif key == "fleet":
            self.reload_fleet()
        elif key == "users":
            self.reload_users()
        elif key == "campaigns":
            self.reload_admin_campaigns()
        repolish_widget_tree(self.pages[key])

    def _heading(self, text: str) -> QLabel:
        label = QLabel(text)
        label.setObjectName("AdminSubheading")
        label.setWordWrap(True)
        return label

    def _muted(self, text: str) -> QLabel:
        label = QLabel(text)
        label.setObjectName("AdminMuted")
        label.setWordWrap(True)
        return label

    def _badge(self, text: str, color: str, bg: str) -> QLabel:
        label = QLabel(text)
        label.setObjectName("AdminBadge")
        label.setAlignment(Qt.AlignCenter)
        label.setStyleSheet(f"QLabel#AdminBadge {{ color:{color}; background:{bg}; border:1px solid {color}; }}")
        return label

    def _table_header(self, columns: list[str], stretches: list[int]) -> QFrame:
        frame = QFrame()
        frame.setObjectName("AdminTableHeader")
        frame.setFixedHeight(54)
        layout = QGridLayout(frame)
        layout.setContentsMargins(24, 0, 24, 0)
        layout.setSpacing(10)
        for col, text in enumerate(columns):
            label = self._muted(text.upper())
            label.setStyleSheet(f"color:{TEXT_MUTED}; font-size:12px; font-weight:900; letter-spacing:1px;")
            label.setAlignment(Qt.AlignRight if col == len(columns) - 1 else Qt.AlignLeft | Qt.AlignVCenter)
            layout.addWidget(label, 0, col)
            layout.setColumnStretch(col, stretches[col])
        return frame

    def _table_row(self, stretches: list[int]) -> tuple[QFrame, QGridLayout]:
        frame = QFrame()
        frame.setObjectName("AdminTableRow")
        frame.setAttribute(Qt.WA_StyledBackground, True)
        frame.setFixedHeight(76)
        layout = QGridLayout(frame)
        layout.setContentsMargins(24, 0, 24, 0)
        layout.setHorizontalSpacing(12)
        layout.setVerticalSpacing(6)
        for col, stretch in enumerate(stretches):
            layout.setColumnStretch(col, stretch)
        return frame, layout

    def _add_form_block(self, parent: QVBoxLayout, label_text: str, widget: QWidget, placeholder: str | None = None) -> None:
        label = self._muted(label_text)
        if isinstance(widget, QLineEdit) and placeholder:
            widget.setPlaceholderText(placeholder)
        parent.addWidget(label)
        parent.addWidget(widget)

    def _campaign_date_box(self, title: str, picker: DatePickerButton) -> QFrame:
        box = card_frame("AdminDateBox")
        box.setFixedHeight(72)
        layout = QVBoxLayout(box)
        layout.setContentsMargins(16, 10, 16, 10)
        layout.setSpacing(4)
        label = QLabel(title)
        label.setObjectName("AdminDateLabel")
        layout.addWidget(label)
        layout.addWidget(picker)
        return box

    def _sync_campaign_date_range(self) -> None:
        if not hasattr(self, "campaign_start") or not hasattr(self, "campaign_end"):
            return
        if self.campaign_end.date() < self.campaign_start.date():
            self.campaign_end.blockSignals(True)
            self.campaign_end.setDate(self.campaign_start.date())
            self.campaign_end.blockSignals(False)

    def _sync_campaign_discount_label(self, value: int) -> None:
        self.campaign_discount_label.setText("Ayrıcalık" if value == 0 else f"%{value} indirim")

    def reload_dashboard(self) -> None:
        clear_layout(self.stats_row)
        stats = self.db.get_admin_stats()
        for title, key, color, icon in [
            ("Toplam Araç", "total_cars", ADMIN_GREEN, "▰"),
            ("Aktif Kiralamalar", "active_reservations", "#2196F3", "⚿"),
            ("Toplam Kullanıcı", "total_users", "#FF9800", "●"),
        ]:
            self.stats_row.addWidget(self._stat_card(title, str(stats[key]), color, icon))

        clear_layout(self.operations_layout)
        self.operations_layout.addWidget(self._heading("Son Operasyonlar"))
        self.operations_layout.addSpacing(10)
        operations = self.db.list_recent_admin_operations()
        if not operations:
            self.operations_layout.addWidget(self._muted("Henüz operasyon kaydı yok."))
            return
        for op in operations[:5]:
            self.operations_layout.addWidget(self._operation_row(op))
        self.operations_layout.addStretch()

    def _stat_card(self, title: str, value: str, color: str, icon: str) -> QFrame:
        card = card_frame("AdminKpi")
        card.setMinimumHeight(188)
        card.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        layout = QVBoxLayout(card)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        content = QVBoxLayout()
        content.setContentsMargins(28, 28, 28, 22)
        content.setSpacing(6)
        label = QLabel(title)
        label.setObjectName("AdminKpiTitle")
        label.setAlignment(Qt.AlignCenter)
        metric = QLabel(value)
        metric.setObjectName("AdminMetric")
        metric.setAlignment(Qt.AlignCenter)
        metric.setStyleSheet("color:#FFFFFF;")

        circle = QFrame()
        circle.setObjectName("AdminIconCircle")
        circle.setFixedSize(68, 68)
        circle.setStyleSheet(f"QFrame#AdminIconCircle {{ background: {self._color_rgba(color, 0.14)}; border-radius: 34px; }}")
        circle_layout = QVBoxLayout(circle)
        circle_layout.setContentsMargins(0, 0, 0, 0)
        icon_label = QLabel(icon)
        icon_label.setObjectName("AdminKpiIcon")
        icon_label.setAlignment(Qt.AlignCenter)
        icon_label.setStyleSheet(f"color:{color};")
        circle_layout.addWidget(icon_label)

        content.addWidget(label)
        content.addWidget(metric)
        content.addSpacing(2)
        content.addWidget(circle, alignment=Qt.AlignHCenter)
        content.addStretch()
        layout.addLayout(content, 1)
        bar = QFrame()
        bar.setObjectName("AdminKpiBar")
        bar.setStyleSheet(f"QFrame#AdminKpiBar {{ background: {color}; border: none; min-height: 4px; max-height: 4px; }}")
        layout.addWidget(bar)
        return card

    def _operation_row(self, op: dict) -> QWidget:
        row = QFrame()
        row.setObjectName("AdminOperationRow")
        row.setAttribute(Qt.WA_StyledBackground, True)
        row.setFixedHeight(86)
        layout = QHBoxLayout(row)
        layout.setContentsMargins(0, 8, 0, 8)
        layout.setSpacing(18)
        kind = str(op.get("kind", "info"))
        if kind == "reservation":
            color, icon_text = "#2196F3", "⊙"
        elif kind == "campaign":
            color, icon_text = ACCENT, "♛"
        else:
            color, icon_text = ADMIN_GREEN, "✓"
        icon_box = QFrame()
        icon_box.setObjectName("AdminOperationIcon")
        icon_box.setFixedSize(48, 48)
        icon_box.setStyleSheet(f"QFrame#AdminOperationIcon {{ background: {self._color_rgba(color, 0.14)}; border-radius: 24px; }}")
        icon_layout = QVBoxLayout(icon_box)
        icon_layout.setContentsMargins(0, 0, 0, 0)
        icon = QLabel(icon_text)
        icon.setAlignment(Qt.AlignCenter)
        icon.setStyleSheet(f"color:{color}; font-size:20px; font-weight:900; background:transparent;")
        icon_layout.addWidget(icon)
        text = QVBoxLayout()
        text.setSpacing(4)
        title = QLabel(str(op.get("title", "Operasyon")))
        title.setStyleSheet("font-size:16px; font-weight:900; background:transparent;")
        message = self._muted(str(op.get("message", "")))
        message.setStyleSheet(f"color:{TEXT_MUTED}; font-size:14px; font-weight:650; background:transparent;")
        time_label = self._muted(NotificationPopup._relative_time(str(op.get("created_at", ""))))
        time_label.setMinimumWidth(120)
        time_label.setAlignment(Qt.AlignRight)
        time_label.setStyleSheet("color:#FFFFFF; font-size:13px; font-weight:850; background:transparent;")
        text.addWidget(title)
        text.addWidget(message)
        layout.addWidget(icon_box)
        layout.addLayout(text, 1)
        layout.addWidget(time_label)
        return row

    def _color_rgba(self, color: str, alpha: float) -> str:
        qcolor = QColor(color)
        return f"rgba({qcolor.red()}, {qcolor.green()}, {qcolor.blue()}, {max(0, min(255, int(alpha * 255)))})"

    def reload_fleet(self) -> None:
        clear_layout(self.fleet_table_layout)
        stretches = [4, 3, 2, 1]
        self.fleet_table_layout.addWidget(self._fleet_table_header(stretches))
        cars = self.db.list_cars(include_inactive=False)
        if not cars:
            empty = self._muted("Filoda aktif araç bulunmuyor.")
            empty.setContentsMargins(24, 24, 24, 24)
            self.fleet_table_layout.addWidget(empty)
            repolish_widget_tree(self.fleet_table)
            return
        for car in cars:
            row, grid = self._fleet_table_row(stretches)
            model = QLabel(str(car["model"]))
            model.setObjectName("AdminFleetModel")
            status_color = ADMIN_GREEN if car["status"] == "Musait" else ("#FF9800" if car["status"] == "Kirada" else "#2196F3")
            status_bg = "rgba(76,175,80,35)" if car["status"] == "Musait" else ("rgba(255,152,0,35)" if car["status"] == "Kirada" else "rgba(33,150,243,35)")
            actions = QWidget()
            a_layout = QHBoxLayout(actions)
            a_layout.setContentsMargins(0, 0, 0, 0)
            a_layout.setSpacing(10)
            a_layout.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
            edit = QPushButton("Düzenle")
            edit.setObjectName("AdminEditAction")
            edit.setFixedSize(86, 36)
            edit.setCursor(Qt.PointingHandCursor)
            edit.setToolTip("Aracı düzenle")
            edit.clicked.connect(lambda _, c=car: self.edit_car_dialog(c))
            delete = QPushButton("Sil")
            delete.setObjectName("AdminDeleteAction")
            delete.setFixedSize(62, 36)
            delete.setCursor(Qt.PointingHandCursor)
            delete.setToolTip("Aracı silmeden önce onay istenir")
            delete.clicked.connect(lambda _, c=car: self.confirm_delete_car(c))
            a_layout.addWidget(edit)
            a_layout.addWidget(delete)
            category = QLabel(pretty(car["category"]))
            category.setStyleSheet(f"color:{TEXT_MUTED}; font-size:17px; font-weight:650;")
            status = self._badge(pretty(car["status"]), status_color, status_bg)
            status.setFixedWidth(78)
            grid.addWidget(model, 0, 0)
            grid.addWidget(category, 0, 1)
            grid.addWidget(status, 0, 2, alignment=Qt.AlignLeft | Qt.AlignVCenter)
            grid.addWidget(actions, 0, 3)
            self.fleet_table_layout.addWidget(row)
        repolish_widget_tree(self.fleet_table)

    def _fleet_table_header(self, stretches: list[int]) -> QFrame:
        frame = QFrame()
        frame.setObjectName("AdminTableHeader")
        frame.setFixedHeight(54)
        layout = QGridLayout(frame)
        layout.setContentsMargins(24, 0, 24, 0)
        layout.setHorizontalSpacing(12)
        headers = ["ARAÇ MODEL", "KATEGORİ", "DURUM", "AKSİYON"]
        for col, text in enumerate(headers):
            label = QLabel(text)
            label.setObjectName("AdminTableHeadText")
            label.setAlignment(Qt.AlignRight if col == 3 else Qt.AlignLeft | Qt.AlignVCenter)
            layout.addWidget(label, 0, col)
            layout.setColumnStretch(col, stretches[col])
        return frame

    def _fleet_table_row(self, stretches: list[int]) -> tuple[QFrame, QGridLayout]:
        frame = QFrame()
        frame.setObjectName("AdminFleetRow")
        frame.setAttribute(Qt.WA_StyledBackground, True)
        frame.setFixedHeight(68)
        layout = QGridLayout(frame)
        layout.setContentsMargins(24, 0, 24, 0)
        layout.setHorizontalSpacing(12)
        for col, stretch in enumerate(stretches):
            layout.setColumnStretch(col, stretch)
        return frame, layout

    def add_car_dialog(self) -> None:
        dialog = AdminCarDialog(self, self.assets_dir)
        if dialog.exec_() != QDialog.Accepted:
            return
        payload = dialog.payload()
        self.db.create_car(**payload)
        self.reload_fleet()
        self.reload_dashboard()
        self.toast("Araç Eklendi", f"{payload['model']} filoya eklendi.")

    def edit_car_dialog(self, car: dict) -> None:
        fresh = self.db.get_car(int(car["id"])) or car
        dialog = AdminCarDialog(self, self.assets_dir, fresh)
        if dialog.exec_() != QDialog.Accepted:
            return
        payload = dialog.payload()
        self.db.update_car(int(fresh["id"]), **payload)
        self.reload_fleet()
        self.reload_dashboard()
        self.toast("Araç Güncellendi", f"{payload['model']} bilgileri kaydedildi.")

    def confirm_delete_car(self, car: dict) -> None:
        message = (
            f"{car['model']} aracını filodan kaldırmak istediğinize emin misiniz?\n\n"
            "Bu işlem aracı müşteri ekranlarından gizler. Gerektiğinde veritabanından tekrar aktif edilebilir."
        )
        reply = QMessageBox.question(
            self,
            "Araç Silme Onayı",
            message,
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )
        if reply != QMessageBox.Yes:
            self.toast("Silme İptal", "Araç silme işlemi yapılmadı.")
            return
        self.delete_car(int(car["id"]), str(car["model"]))

    def delete_car(self, car_id: int, model: str | None = None) -> None:
        self.db.delete_car(car_id)
        self.reload_fleet()
        self.reload_dashboard()
        self.toast("Araç Silindi", f"{model or 'Araç'} aktif filodan kaldırıldı.")

    def reload_users(self) -> None:
        clear_layout(self.users_table_layout)
        stretches = [23, 25, 12, 27, 13]
        self.users_table_layout.addWidget(self._table_header(["Kullanıcı", "Rol", "Durum", "Yetki Değiştir", "İşlem"], stretches))
        users = self.db.list_manageable_users(self.user["id"])
        self.users_table.setFixedHeight(54 + max(1, len(users)) * 76)
        if not users:
            row, grid = self._table_row(stretches)
            empty = self._muted("Yönetilebilir müşteri bulunamadı.")
            empty.setStyleSheet(f"color:{TEXT_MUTED}; font-size:15px; font-weight:800;")
            grid.addWidget(empty, 0, 0, 1, len(stretches))
            self.users_table_layout.addWidget(row)
            repolish_widget_tree(self.users_table)
            return
        for user in users:
            row, grid = self._table_row(stretches)
            user_cell = QWidget()
            u_layout = QHBoxLayout(user_cell)
            u_layout.setContentsMargins(0, 0, 0, 0)
            u_layout.setSpacing(12)
            avatar_filename = str(user.get("avatar_filename") or DatabaseManager.DEFAULT_AVATAR_FILENAME)
            avatar = RoundImageLabel(self.assets_dir / avatar_filename, 36)
            name_box = QVBoxLayout()
            name_box.setContentsMargins(0, 0, 0, 0)
            name_box.setSpacing(0)
            name = QLabel(str(user["full_name"]))
            name.setStyleSheet("font-weight:900; font-size:17px;")
            name_box.addWidget(name)
            u_layout.addWidget(avatar)
            u_layout.addLayout(name_box)
            u_layout.addStretch()
            combo = QComboBox()
            combo.setObjectName("AdminRoleCombo")
            combo.addItem("Standart Müşteri", "customer")
            combo.addItem("Elite Müşteri", "elite")
            combo.addItem("Admin", "admin")
            idx = combo.findData(user["role"])
            combo.setCurrentIndex(max(0, idx))
            combo.setFixedSize(160, 34)
            role_color = ACCENT if user["role"] == "elite" else (ADMIN_GREEN if user["role"] == "admin" else "#FFFFFF")
            status_color = ADMIN_GREEN if user["status"] == "active" else DANGER
            status_bg = "rgba(76,175,80,35)" if user["status"] == "active" else "rgba(239,68,68,35)"
            actions = QWidget()
            a_layout = QHBoxLayout(actions)
            a_layout.setContentsMargins(0, 0, 0, 0)
            a_layout.setSpacing(10)
            save = QPushButton("Kaydet")
            save.setObjectName("AdminSaveRole")
            save.setFixedSize(76, 32)
            save.clicked.connect(lambda _, uid=user["id"], cb=combo: self.save_user_role(uid, cb.currentData()))
            status_action = UserStatusIconButton(user["status"] == "active")
            status_action.setToolTip("Kullanıcıyı pasifleştir" if user["status"] == "active" else "Kullanıcıyı aktifleştir")
            status_action.clicked.connect(lambda _, uid=user["id"], status=user["status"]: self.toggle_user_status(uid, status))
            a_layout.addWidget(save)
            a_layout.addWidget(status_action)
            role = QLabel(pretty(user["member_status"]))
            role.setStyleSheet(f"color:{role_color}; font-size:18px; font-weight:900;")
            badge = self._badge(pretty(user["status"]), status_color, status_bg)
            badge.setFixedSize(44, 22)
            role.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
            grid.addWidget(user_cell, 0, 0, alignment=Qt.AlignLeft | Qt.AlignVCenter)
            grid.addWidget(role, 0, 1, alignment=Qt.AlignLeft | Qt.AlignVCenter)
            grid.addWidget(badge, 0, 2, alignment=Qt.AlignLeft | Qt.AlignVCenter)
            grid.addWidget(combo, 0, 3, alignment=Qt.AlignLeft | Qt.AlignVCenter)
            grid.addWidget(actions, 0, 4, alignment=Qt.AlignRight | Qt.AlignVCenter)
            grid.setAlignment(actions, Qt.AlignRight | Qt.AlignVCenter)
            self.users_table_layout.addWidget(row)
        repolish_widget_tree(self.users_table)

    def save_user_role(self, user_id: int, role: str) -> None:
        self.db.update_user_role(user_id, role, notify=True)
        self.reload_users()
        self.reload_dashboard()
        self.toast("Yetki Güncellendi", "Kullanıcı yetkileri kaydedildi.")

    def toggle_user_status(self, user_id: int, current_status: str) -> None:
        next_status = "inactive" if current_status == "active" else "active"
        self.db.update_user_status(user_id, next_status, notify=True)
        self.reload_users()
        self.toast("Durum Güncellendi", "Kullanıcı durumu kaydedildi.")

    def create_campaign(self) -> None:
        if not self.campaign_title.text().strip() or not self.campaign_desc.text().strip():
            QMessageBox.warning(self, "Eksik Bilgi", "Kampanya adı ve açıklama zorunludur.")
            return
        target = "Elite Uyeler" if "Elite" in self.campaign_target.currentText() else "Tum Musteriler"
        category = "Tum Araclar" if self.campaign_category.currentText() == "Tüm Araçlar" else self.campaign_category.currentText()
        title = self.campaign_title.text().strip()
        starts_at = self.campaign_start.date().toString("yyyy-MM-dd")
        ends_at = self.campaign_end.date().toString("yyyy-MM-dd")
        try:
            self.db.create_campaign(
                title,
                self.campaign_desc.text(),
                target,
                notify=True,
                discount_percent=self.campaign_discount.value(),
                category=category,
                starts_at=starts_at,
                ends_at=ends_at,
            )
        except ValueError:
            QMessageBox.warning(self, "Tarih Hatası", "Kampanya bitiş tarihi başlangıç tarihinden önce olamaz.")
            return
        self.campaign_title.clear()
        self.campaign_desc.clear()
        self.campaign_discount.setValue(20)
        self.campaign_category.setCurrentIndex(0)
        self.campaign_start.setDate(QDate.currentDate())
        self.campaign_end.setDate(QDate.currentDate().addDays(7))
        self.reload_admin_campaigns()
        self.reload_dashboard()
        self.toast("Kampanya Yayınlandı", f"{title} hedef müşterilere duyuruldu.")

    def reload_admin_campaigns(self) -> None:
        clear_layout(self.admin_campaign_list)
        campaigns = self.db.list_campaigns()
        if not campaigns:
            self.admin_campaign_list.addWidget(self._muted("Aktif kampanya bulunmuyor."))
            if hasattr(self, "pages"):
                repolish_widget_tree(self.pages["campaigns"])
            return
        for campaign in campaigns:
            row = card_frame("AdminCampaignCard")
            row.setMinimumHeight(104)
            layout = QHBoxLayout(row)
            layout.setContentsMargins(14, 12, 14, 12)
            layout.setSpacing(14)

            accent = QFrame()
            accent.setObjectName("AdminCampaignAccent")
            accent.setFixedWidth(4)
            layout.addWidget(accent)

            text = QVBoxLayout()
            text.setContentsMargins(0, 0, 0, 0)
            text.setSpacing(7)

            top = QHBoxLayout()
            top.setContentsMargins(0, 0, 0, 0)
            top.setSpacing(10)
            title = QLabel(campaign["title"])
            title.setObjectName("AdminCampaignTitle")
            title.setWordWrap(False)
            top.addWidget(title, 1)

            discount = int(campaign.get("discount_percent") or 0)
            category = "Tüm Araçlar" if campaign.get("category") == "Tum Araclar" else pretty(campaign.get("category", ""))
            tag = QLabel(f"%{discount}" if discount else "Ayrıcalık")
            tag.setObjectName("AdminCampaignTag")
            tag.setAlignment(Qt.AlignCenter)
            top.addWidget(tag)
            text.addLayout(top)

            desc = QLabel(campaign["description"])
            desc.setObjectName("AdminCampaignDesc")
            desc.setWordWrap(True)
            text.addWidget(desc)

            meta = QLabel(f"{category}  •  {pretty(campaign['target'])}  •  {campaign_period_label(campaign)}")
            meta.setObjectName("AdminCampaignMeta")
            meta.setWordWrap(True)
            text.addWidget(meta)

            layout.addLayout(text, 1)
            delete = QPushButton("Sil")
            delete.setObjectName("AdminCampaignDelete")
            delete.setFixedSize(54, 40)
            delete.clicked.connect(lambda _, cid=campaign["id"]: self.delete_campaign(cid))
            layout.addWidget(delete, alignment=Qt.AlignVCenter)
            self.admin_campaign_list.addWidget(row)
        if hasattr(self, "pages"):
            repolish_widget_tree(self.pages["campaigns"])

    def delete_campaign(self, campaign_id: int) -> None:
        self.db.delete_campaign(campaign_id)
        self.reload_admin_campaigns()
        self.reload_dashboard()
        self.toast("Kampanya Kaldırıldı", "Kampanya aktif listeden kaldırıldı.")

    def show_notifications(self) -> None:
        notifications = self.db.list_notifications(self.user["id"])
        if hasattr(self, "notification_popup") and self.notification_popup.isVisible():
            self.notification_popup.close()
            return
        self.notification_popup = NotificationPopup(self, notifications, self._mark_notifications_read)
        global_pos = self.notif_btn.mapToGlobal(self.notif_btn.rect().bottomRight())
        global_pos.setX(global_pos.x() - self.notification_popup.width())
        global_pos.setY(global_pos.y() + 10)
        self.notification_popup.move(global_pos)
        self.notification_popup.show()

    def _mark_notifications_read(self) -> None:
        self.db.mark_notifications_read(self.user["id"])
        self.toast("Bildirimler", "Tüm bildirimler okundu olarak işaretlendi.")

    def toast(self, title: str, message: str) -> None:
        if not hasattr(self, "_active_toasts"):
            self._active_toasts = []
        toast = ToastMessage(self, title, message, "success")
        self._active_toasts.append(toast)
        toast.destroyed.connect(lambda: self._active_toasts.remove(toast) if toast in self._active_toasts else None)
        toast.show_animated()


class GodModeBackground(QWidget):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setAttribute(Qt.WA_TransparentForMouseEvents)
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update)
        self.timer.start(50)
        self.particles: list[dict[str, float]] = []
        for _ in range(70):
            self.particles.append({
                "x": random.uniform(0, 1),
                "y": random.uniform(0, 1),
                "speed": random.uniform(0.001, 0.003),
                "size": random.uniform(1.5, 3.5),
            })

    def paintEvent(self, event) -> None:  # noqa: N802
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.fillRect(self.rect(), QColor("#010101"))
        
        grad = QRadialGradient(self.width() / 2, self.height() / 2, self.width())
        grad.setColorAt(0, QColor(212, 175, 55, 12))
        grad.setColorAt(1, QColor(1, 1, 1, 255))
        painter.fillRect(self.rect(), grad)

        painter.setPen(Qt.NoPen)
        for p in self.particles:
            p["y"] -= p["speed"]
            if p["y"] < 0:
                p["y"] = 1.0
                p["x"] = random.uniform(0, 1)
            
            px = int(p["x"] * self.width())
            py = int(p["y"] * self.height())
            size = p["size"]
            
            alpha = int(255 * (1.0 - abs(p["y"] - 0.5) * 2))
            painter.setBrush(QColor(212, 175, 55, max(10, alpha)))
            painter.drawEllipse(px, py, int(size), int(size))
        painter.end()


class SIZCARWindow(QMainWindow):
    def __init__(self, db: DatabaseManager, assets_dir: Path) -> None:
        super().__init__()
        self.db = db
        self.assets_dir = assets_dir
        self.setWindowTitle("SIZCAR - Elite Drive Experience")
        self.resize(1440, 900)
        self.setMinimumSize(1180, 720)
        self.setStyleSheet(APP_QSS)
        
        self.central = QWidget()
        self.setCentralWidget(self.central)
        root_layout = QVBoxLayout(self.central)
        root_layout.setContentsMargins(0, 0, 0, 0)
        
        self.bg = GodModeBackground(self.central)
        self.bg.setGeometry(0, 0, 1440, 900)
        
        self.stack = QStackedWidget()
        self.stack.setStyleSheet("background: transparent;")
        root_layout.addWidget(self.stack)
        self.show_auth()

    def resizeEvent(self, event) -> None:  # noqa: N802
        super().resizeEvent(event)
        if hasattr(self, "bg"):
            self.bg.setGeometry(self.rect())

    def show_auth(self) -> None:
        self._clear_stack()
        self.auth = AuthScreen(self.db, self.login_user, self.assets_dir)
        self.stack.addWidget(self.auth)
        self.stack.setCurrentWidget(self.auth)

    def login_user(self, user: dict) -> None:
        self._clear_stack()
        if user["role"] == "admin":
            app = AdminApp(self.db, user, self.assets_dir, self.show_auth)
        else:
            app = CustomerApp(self.db, user, self.assets_dir, self.show_auth)
        self.stack.addWidget(app)
        self.stack.setCurrentWidget(app)

    def _clear_stack(self) -> None:
        while self.stack.count():
            widget = self.stack.widget(0)
            self.stack.removeWidget(widget)
            widget.deleteLater()
