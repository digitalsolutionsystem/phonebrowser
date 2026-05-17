#!/usr/bin/env python3
import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QToolBar, QAction, QLabel
)
from PyQt5.QtWebEngineWidgets import (
    QWebEngineView, QWebEngineProfile, QWebEngineSettings
)
from PyQt5.QtCore import QUrl

# =========================
# ARGUMENT
# =========================
if len(sys.argv) < 2:
    print("Usage: python3 hp.py domain.com")
    sys.exit(1)

target = sys.argv[1]
if not target.startswith(("http://", "https://")):
    target = "https://" + target

# =========================
# APP INIT
# =========================
app = QApplication(sys.argv)

# =========================
# WINDOW (HYPRLAND SAFE)
# =========================
window = QMainWindow()
window.setWindowTitle(f"Mobile View - {target}")
window.resize(420, 800)  # hint awal saja

# =========================
# WEB VIEW
# =========================
browser = QWebEngineView()
profile = QWebEngineProfile.defaultProfile()

# User-Agent Android (mendekati HP asli)
profile.setHttpUserAgent(
    "Mozilla/5.0 (Linux; Android 13; Pixel 7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/122.0 Mobile Safari/537.36"
)

# Mobile-friendly settings
settings = browser.settings()
settings.setAttribute(QWebEngineSettings.ScrollAnimatorEnabled, True)
settings.setAttribute(QWebEngineSettings.FullScreenSupportEnabled, True)

browser.setZoomFactor(1.0)
browser.setUrl(QUrl(target))

# =========================
# TOOLBAR NAVIGASI
# =========================
toolbar = QToolBar()
toolbar.setMovable(False)
window.addToolBar(toolbar)

btn_back = QAction("◀", window)
btn_back.triggered.connect(browser.back)
toolbar.addAction(btn_back)

btn_forward = QAction("▶", window)
btn_forward.triggered.connect(browser.forward)
toolbar.addAction(btn_forward)

btn_reload = QAction("⟳", window)
btn_reload.triggered.connect(browser.reload)
toolbar.addAction(btn_reload)

# =========================
# ZOOM IN / ZOOM OUT
# =========================
ZOOM_STEP = 0.1
ZOOM_MIN  = 0.3
ZOOM_MAX  = 3.0

zoom_label = QLabel("100%")
zoom_label.setFixedWidth(44)
zoom_label.setStyleSheet("padding: 0 4px; font-size: 12px;")

def zoom_in():
    z = round(min(browser.zoomFactor() + ZOOM_STEP, ZOOM_MAX), 1)
    browser.setZoomFactor(z)
    zoom_label.setText(f"{int(z * 100)}%")

def zoom_out():
    z = round(max(browser.zoomFactor() - ZOOM_STEP, ZOOM_MIN), 1)
    browser.setZoomFactor(z)
    zoom_label.setText(f"{int(z * 100)}%")

toolbar.addSeparator()

btn_zoom_out = QAction("➖", window)
btn_zoom_out.setToolTip("Zoom Out")
btn_zoom_out.triggered.connect(zoom_out)
toolbar.addAction(btn_zoom_out)

toolbar.addWidget(zoom_label)

btn_zoom_in = QAction("➕", window)
btn_zoom_in.setToolTip("Zoom In")
btn_zoom_in.triggered.connect(zoom_in)
toolbar.addAction(btn_zoom_in)

# =========================
# SCROLLBAR: ADA TAPI HIDDEN VISUAL
# =========================
def mobile_fix():
    js = """
    (function () {
        // Pastikan viewport mobile stabil
        let vp = document.querySelector('meta[name=viewport]');
        if (!vp) {
            vp = document.createElement('meta');
            vp.name = 'viewport';
            document.head.appendChild(vp);
        }
        vp.content = 'width=device-width, initial-scale=1.0';

        // Scroll tetap aktif, scrollbar hanya disembunyikan
        const style = document.createElement('style');
        style.innerHTML = `
            /* Firefox */
            * {
                scrollbar-width: none;
            }

            /* Chromium */
            ::-webkit-scrollbar {
                width: 0px;
                height: 0px;
            }

            img, video {
                max-width: 100%;
                height: auto;
                display: block;
            }
        `;
        document.head.appendChild(style);
    })();
    """
    browser.page().runJavaScript(js)

browser.loadFinished.connect(mobile_fix)

# =========================
# AUTO CLEAR CACHE SAAT CLOSE
# =========================
def clear_on_exit():
    profile.cookieStore().deleteAllCookies()
    profile.clearHttpCache()
    profile.clearAllVisitedLinks()

app.aboutToQuit.connect(clear_on_exit)

# =========================
# FINAL SETUP
# =========================
window.setCentralWidget(browser)
window.show()

sys.exit(app.exec_())
