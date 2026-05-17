# 📱 HP-Py Browser

A lightweight mobile browser emulator for Linux. Opens websites in a vertical smartphone viewport with an Android User-Agent, so websites automatically serve their mobile version.

Built with Python 3 + PyQt5.

---

## ✨ Features

- 📐 Vertical window layout simulating an Android screen
- 🤖 Android User-Agent (Chrome Mobile)
- ◀ ▶ ⟳ Navigation toolbar (Back, Forward, Reload)
- 🔍 Zoom In / Zoom Out with live percentage indicator
- 🧹 Auto-clear cookies, cache, and visited links on close
- 🪟 Hyprland / Tiling WM compatible (`WM_CLASS: hp-browser`)
- 🐚 Runs as a global terminal command (`hp website.com`)

---

## 📦 Requirements

- Python **3.8+**
- PyQt5
- PyQtWebEngine

Install dependencies:

```bash
pip install PyQt5 PyQtWebEngine
```

> On Arch / Manjaro, you can also use pacman:
> ```bash
> sudo pacman -S python-pyqt5 python-pyqt5-webengine
> ```

> On Debian / Ubuntu:
> ```bash
> sudo apt install python3-pyqt5 python3-pyqt5.qtwebengine
> ```

---

## 🚀 Usage

```bash
python3 phone_browser.py google.com
python3 phone_browser.py https://twitter.com
python3 phone_browser.py instagram.com
```

---

## ⚡ Install as Global Command (`hp`)

Run once to set up the `hp` command system-wide in your terminal:

```bash
# 1. Copy script to local bin
cp phone_browser.py ~/.local/bin/hp.py

# 2. Create fish function (Fish shell)
mkdir -p ~/.config/fish/functions
echo 'function hp
    python3 ~/.local/bin/hp.py $argv > /dev/null 2>&1 &
    disown
end' > ~/.config/fish/functions/hp.fish

source ~/.config/fish/functions/hp.fish
```

> For Bash / Zsh, add this to `~/.bashrc` or `~/.zshrc`:
> ```bash
> function hp() {
>     python3 ~/.local/bin/hp.py "$@" > /dev/null 2>&1 &
>     disown
> }
> ```

After setup, use from anywhere:

```bash
hp google.com
hp https://sambalin.vercel.app/
hp youtube.com
```

The terminal is immediately free after launch — browser opens in the background.

---

## 🪟 Hyprland Floating Rule (Optional)

Add to `~/.config/hypr/hyprland.conf` to make the window float automatically:

```conf
windowrulev2 = float, class:^(hp-browser)$
windowrulev2 = size 420 800, class:^(hp-browser)$
windowrulev2 = center, class:^(hp-browser)$
```

---

## 🔒 Privacy

- No browsing history saved to disk
- Cookies, HTTP cache, and visited links are wiped automatically on every close
- Each session starts completely clean

---

## 📁 File Structure

```
hp-py/
├── phone_browser.py   # Main script
└── README.md
```
