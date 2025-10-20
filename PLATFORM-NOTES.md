# Platform-Specific Notes

This document contains detailed information about platform-specific features, limitations, and optimizations.

## macOS

### System Integration

**Notifications:**
- Uses AppleScript (`osascript`) for native notifications
- Notifications appear in Notification Center
- Sound: "Glass.aiff" system sound
- No additional permissions required

**Sound:**
- Uses `afplay` for audio playback
- Plays system sound: `/System/Library/Sounds/Glass.aiff`
- Fallback to terminal bell if sound fails

**Permissions:**
The script only requires:
- Python 3.6+ (pre-installed on macOS 10.15+)
- No accessibility permissions needed
- No special app permissions required

### Installation Locations

**System-wide installation:**
```bash
sudo ln -s /path/to/pomodoro.py /usr/local/bin/pomodoro
```

**User installation:**
```bash
ln -s /path/to/pomodoro.py ~/bin/pomodoro
# Add ~/bin to PATH in ~/.zshrc or ~/.bash_profile
```

### macOS Versions

- **Tested on:** macOS 10.15+ (Catalina and later)
- **Should work on:** macOS 10.12+ (Sierra and later)
- **Python version:** macOS 10.15+ includes Python 3 by default

### Known Issues

None currently. If notifications don't appear:
1. Check System Preferences → Notifications → Script Editor
2. Make sure "Allow Notifications" is enabled

---

## iOS

### Pythonista 3

**Compatibility:**
- Requires Pythonista 3 (not Pythonista 2)
- iOS 10.0 or later
- iPhone, iPad, and iPod touch

**Limitations:**
- Cannot run in background when app is closed
- Notifications only work when Pythonista is active
- No system-wide notifications (use Pythonista notification module)

**Workarounds:**
1. Enable "Keep Screen Awake" in Pythonista settings
2. Use Guided Access to prevent app switching
3. Consider using iOS Shortcuts for background timers

**Enhanced iOS Notifications:**

Add this to the top of `pomodoro.py` for better iOS integration:

```python
import sys

# iOS notification support
try:
    import notification
    PLATFORM_IOS = True
except ImportError:
    PLATFORM_IOS = False

# In the notify method, add:
if PLATFORM_IOS:
    notification.schedule(message, title=title, sound_name='default')
```

### Alternative iOS Solutions

**a-Shell / a-Shell Mini:**
- Free terminal emulator for iOS
- Runs Python scripts natively
- Better for terminal-style workflows
- Same limitations regarding background execution

**iOS Shortcuts:**
- Can create simple Pomodoro timers
- Runs in background
- Limited customization compared to Python script

---

## Linux

### Desktop Environments

**Tested on:**
- Ubuntu 20.04+ (GNOME)
- Fedora 35+ (GNOME)
- Arch Linux (KDE, XFCE)
- Debian 11+ (various DEs)

**Notifications:**
Uses `notify-send` from `libnotify`:
- **GNOME:** Full support with action buttons
- **KDE:** Full support via KNotify
- **XFCE:** Basic notification support
- **i3/Sway:** Requires `dunst` or similar notification daemon

**Sound:**
Tries in order:
1. `paplay` (PulseAudio) - `/usr/share/sounds/freedesktop/stereo/complete.oga`
2. `aplay` (ALSA) - fallback sound
3. Terminal bell (`\a`) - final fallback

### Installation

**Debian/Ubuntu:**
```bash
sudo apt-get install python3 libnotify-bin pulseaudio-utils
```

**Fedora/RHEL:**
```bash
sudo dnf install python3 libnotify pulseaudio-utils
```

**Arch Linux:**
```bash
sudo pacman -S python libnotify pulseaudio
```

**Alpine Linux:**
```bash
apk add python3 libnotify pulseaudio-utils
```

### Systemd Integration (Optional)

Create a user service for automatic startup:

```bash
# ~/.config/systemd/user/pomodoro.service
[Unit]
Description=Pomodoro Timer

[Service]
ExecStart=/usr/bin/python3 /path/to/pomodoro.py
Restart=on-failure

[Install]
WantedBy=default.target
```

Enable:
```bash
systemctl --user enable pomodoro.service
systemctl --user start pomodoro.service
```

### Known Issues

**WSL (Windows Subsystem for Linux):**
- Notifications may not work in WSL1
- WSL2: Requires WSLg for GUI notifications
- Sound may require PulseAudio configuration

**Wayland:**
- Works correctly with Wayland compositors
- No X11-specific dependencies

---

## Windows

### System Requirements

- Windows 10 (1809) or later (required for Toast notifications)
- Windows 11 (all versions)
- PowerShell 5.0+ (included with Windows 10)

### Notifications

**Toast Notifications:**
- Uses Windows.UI.Notifications via PowerShell
- Appears in Action Center
- Clickable notifications
- Grouped under "Pomodoro Timer"

**Limitations:**
- Requires PowerShell execution policy to allow scripts
- May need administrator privileges for first run

**Fix notification issues:**
```powershell
# Run as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Sound

- Uses system beep/terminal bell
- No sound file playback (Windows doesn't include standard sound files)
- Can be enhanced with `winsound` module

**Enhanced Windows sound:**
```python
try:
    import winsound
    winsound.MessageBeep(winsound.MB_OK)
except ImportError:
    print("\a")  # fallback to beep
```

### Installation

**Using Python from python.org:**
```powershell
# Install Python (if not already installed)
# Download from https://www.python.org/downloads/
# Make sure to check "Add Python to PATH"

# Clone repository
git clone https://github.com/Charlescmv/Pomodoro.git
cd Pomodoro

# Run
python pomodoro.py
```

**Using Microsoft Store Python:**
```powershell
# Install from Microsoft Store (search "Python 3.11")
python3 pomodoro.py
```

### Creating a Shortcut

1. Right-click `pomodoro.py` → Create shortcut
2. Right-click shortcut → Properties
3. Change Target to: `python.exe "C:\path\to\pomodoro.py"`
4. Change "Start in" to the directory containing the script
5. Optional: Change icon

### Windows Terminal Integration

Add to Windows Terminal settings:

```json
{
    "name": "Pomodoro Timer",
    "commandline": "python C:\\path\\to\\pomodoro.py",
    "icon": "🍅"
}
```

### Known Issues

**PowerShell Execution Policy:**
If notifications fail, check execution policy:
```powershell
Get-ExecutionPolicy
```

If set to "Restricted", change it:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**Windows 7/8:**
Not supported - Toast notifications require Windows 10+
Fallback: Only console output will work

---

## Cross-Platform Best Practices

### Unicode Support

All platforms support Unicode in Python 3:
- Emojis work in console output
- UTF-8 encoding assumed
- No special configuration needed

### Time Precision

- Uses Python's `time.sleep(1)` for countdown
- Actual precision: ~50-100ms (platform dependent)
- Drift correction: Not implemented (acceptable for minute-scale timers)

### Keyboard Interrupts

- Ctrl+C gracefully stops the timer on all platforms
- Shows completed cycle count
- No cleanup required

### File Locations

**Config files (future feature):**
- macOS/Linux: `~/.config/pomodoro/`
- Windows: `%APPDATA%\Pomodoro\`

**Logs (if implemented):**
- macOS/Linux: `~/.local/share/pomodoro/`
- Windows: `%LOCALAPPDATA%\Pomodoro\`

---

## Performance

### Resource Usage

- **Memory:** < 10 MB
- **CPU:** < 1% (mostly sleeping)
- **Network:** None
- **Disk:** None (unless logging added)

### Battery Impact

- Minimal impact on laptop/mobile battery
- Python sleep is efficient
- Notification system calls are infrequent

---

## Security

### Permissions Required

- **None** - Script runs in user space
- No network access
- No file system writes (unless extended)
- No privileged operations

### Data Privacy

- No data collection
- No telemetry
- No external connections
- All processing is local

---

## Future Enhancements

Possible platform-specific improvements:

**macOS:**
- Menu bar app using `rumps`
- Dock badge showing remaining time
- AppleScript integration for Calendar/Reminders

**iOS:**
- Native Swift app
- Widget support
- Background notifications
- Health app integration

**Linux:**
- D-Bus integration
- MPRIS control
- i3/Sway status bar integration

**Windows:**
- System tray icon
- Windows Timeline integration
- Cortana/voice control

**All Platforms:**
- Statistics and history tracking
- Configurable notification sounds
- Web dashboard
- Multi-device sync
