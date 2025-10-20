# Installation Guide

## macOS

### Requirements
- Python 3.6 or higher (macOS 10.15+ includes Python 3)

### Installation

1. Clone or download the repository:
```bash
git clone https://github.com/Charlescmv/Pomodoro.git
cd Pomodoro
```

2. Make the script executable:
```bash
chmod +x pomodoro.py
```

3. (Optional) Create a symbolic link for easy access:
```bash
sudo ln -s $(pwd)/pomodoro.py /usr/local/bin/pomodoro
```

4. Run the timer:
```bash
./pomodoro.py
# or if you created the symbolic link:
pomodoro
```

### macOS Permissions

The timer uses native macOS notifications via `osascript`. No additional permissions are required.

---

## iOS (using Pythonista)

### Requirements
- [Pythonista 3](https://apps.apple.com/us/app/pythonista-3/id1085978097) app from the App Store

### Installation

1. Install Pythonista 3 from the App Store

2. Open Pythonista and create a new file named `pomodoro.py`

3. Copy the contents of `pomodoro.py` from this repository into the new file

4. Run the script by tapping the play button

### iOS Notes
- Pythonista provides a Python 3 environment on iOS
- Notifications work within the Pythonista app
- For background notifications, consider using Pythonista's notification module
- You can add the script to your home screen as a shortcut using Pythonista's sharing options

### Alternative: iOS Shortcuts
You can also create an iOS Shortcut that:
1. Uses the "Run Script over SSH" action to connect to a Mac running the timer
2. Or uses a-Shell (free) or a-Shell mini to run Python scripts locally

---

## Linux

### Requirements
- Python 3.6 or higher
- `notify-send` (usually pre-installed with desktop environments)

### Installation

#### Ubuntu/Debian
```bash
# Install dependencies (if not already installed)
sudo apt-get update
sudo apt-get install python3 libnotify-bin

# Clone repository
git clone https://github.com/Charlescmv/Pomodoro.git
cd Pomodoro

# Make executable
chmod +x pomodoro.py

# Run
./pomodoro.py
```

#### Fedora/RHEL
```bash
# Install dependencies
sudo dnf install python3 libnotify

# Clone and run
git clone https://github.com/Charlescmv/Pomodoro.git
cd Pomodoro
chmod +x pomodoro.py
./pomodoro.py
```

#### Arch Linux
```bash
# Install dependencies
sudo pacman -S python libnotify

# Clone and run
git clone https://github.com/Charlescmv/Pomodoro.git
cd Pomodoro
chmod +x pomodoro.py
./pomodoro.py
```

---

## Windows

### Requirements
- Python 3.6 or higher

### Installation

1. Install Python from [python.org](https://www.python.org/downloads/)
   - Make sure to check "Add Python to PATH" during installation

2. Clone or download the repository:
```powershell
git clone https://github.com/Charlescmv/Pomodoro.git
cd Pomodoro
```

3. Run the timer:
```powershell
python pomodoro.py
```

### Windows Notes
- Notifications use Windows Toast notifications
- Requires Windows 10 or later for full notification support

---

## Verifying Installation

Test that everything works:

```bash
# Show help
python pomodoro.py --help

# Quick test with 1-minute work and 1-minute break
python pomodoro.py -w 1 -s 1
```

---

## Troubleshooting

### macOS: Notifications not showing
- Check System Preferences → Notifications → Script Editor
- Make sure notifications are enabled

### Linux: notify-send not found
```bash
sudo apt-get install libnotify-bin  # Ubuntu/Debian
sudo dnf install libnotify          # Fedora
sudo pacman -S libnotify           # Arch
```

### iOS: Script not running in Pythonista
- Make sure you're using Pythonista 3 (not Pythonista 2)
- Check that the script syntax is correct
- Try running the built-in Python examples first to verify Pythonista is working

### All Platforms: Python not found
- Make sure Python 3.6+ is installed
- Try using `python3` instead of `python`
- Check PATH environment variable includes Python
