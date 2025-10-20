# Pomodoro Timer

A cross-platform Pomodoro timer that works seamlessly on **macOS**, **iOS**, **Linux**, and **Windows**.

## Features

- **Cross-platform compatibility**: Works on macOS, iOS (via Pythonista), Linux, and Windows
- **Native notifications**: Platform-specific notifications on all supported systems
- **Sound alerts**: Audio notifications when sessions complete
- **Customizable durations**: Configure work, short break, and long break durations
- **Configurable cycles**: Set how many work sessions before a long break
- **No external dependencies**: Uses only Python standard library
- **Simple CLI interface**: Easy to use command-line interface
- **Keyboard interrupt handling**: Gracefully handles Ctrl+C

## Quick Start

```bash
# Clone the repository
git clone https://github.com/Charlescmv/Pomodoro.git
cd Pomodoro

# Make executable (macOS/Linux)
chmod +x pomodoro.py

# Run with default settings (25 min work, 5 min break)
python pomodoro.py
```

## Installation

Detailed installation instructions for each platform:

- [macOS Installation](#macos)
- [iOS Installation](#ios)
- [Linux Installation](#linux)
- [Windows Installation](#windows)

See [INSTALL.md](INSTALL.md) for complete installation instructions.

## Usage

### Basic Usage

Run the timer with default settings:
```bash
python pomodoro.py
```

Default settings:
- Work session: 25 minutes
- Short break: 5 minutes
- Long break: 15 minutes
- Cycles before long break: 4

### Custom Settings

Customize the timer duration:

```bash
# 30-minute work sessions with 10-minute breaks
python pomodoro.py --work 30 --short-break 10

# 45-minute work, 15-minute short break, 30-minute long break
python pomodoro.py -w 45 -s 15 -l 30

# Take a long break every 2 cycles instead of 4
python pomodoro.py --cycles 2
```

### Command-Line Options

```
-w, --work         Work session duration in minutes (default: 25)
-s, --short-break  Short break duration in minutes (default: 5)
-l, --long-break   Long break duration in minutes (default: 15)
-c, --cycles       Number of cycles before long break (default: 4)
-h, --help         Show help message
```

### Examples

```bash
# Quick test with 1-minute sessions
python pomodoro.py -w 1 -s 1 -l 2

# Extended focus session
python pomodoro.py -w 50 -s 10 -l 20

# Rapid sprints
python pomodoro.py -w 15 -s 3 -l 10 -c 3
```

## Platform-Specific Features

### macOS
- Native macOS notifications via `osascript`
- System sound alerts using `afplay`
- No additional setup required

### iOS (Pythonista)
- Works with Pythonista 3 app
- In-app notifications
- Can be added to home screen
- Portable Python environment

### Linux
- Desktop notifications via `notify-send`
- Compatible with GNOME, KDE, XFCE, and other desktop environments
- Audio alerts via `paplay` or `aplay`

### Windows
- Windows 10+ Toast notifications
- PowerShell-based notification system
- No additional packages required

## How the Pomodoro Technique Works

1. **Work**: Focus on a single task for 25 minutes
2. **Short Break**: Take a 5-minute break
3. **Repeat**: Complete 4 work/break cycles
4. **Long Break**: Take a longer 15-minute break
5. **Restart**: Begin a new set of cycles

This timer automates this process with native notifications to keep you on track.

## Requirements

- Python 3.6 or higher
- No external Python packages required
- Platform-specific tools (auto-detected):
  - macOS: `osascript` (built-in)
  - Linux: `notify-send` (usually pre-installed)
  - Windows: PowerShell (built-in on Windows 10+)

## Project Structure

```
Pomodoro/
├── pomodoro.py      # Main timer script
├── requirements.txt # Python dependencies (none required)
├── INSTALL.md      # Detailed installation guide
├── README.md       # This file
├── LICENSE         # MIT License
└── .gitignore      # Git ignore patterns
```

## Development

### Running Tests

```bash
# Quick functionality test
python pomodoro.py -w 1 -s 1 -l 1 -c 2
```

### Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Troubleshooting

### Notifications not appearing

**macOS:**
- Check System Preferences → Notifications → Script Editor
- Ensure notifications are enabled

**Linux:**
- Install `libnotify-bin`: `sudo apt-get install libnotify-bin`
- Check desktop environment notification settings

**Windows:**
- Ensure Windows 10 or later
- Check notification settings in Windows Settings

### Sound not playing

The timer will continue to work even if sound alerts fail. Console notifications will still appear.

### Python not found

- Verify Python 3.6+ is installed: `python --version` or `python3 --version`
- Add Python to your system PATH
- Try using `python3` instead of `python`

## Alternatives & Extensions

This is a simple CLI tool. For additional features, consider:
- **GUI version**: Build with tkinter or PyQt
- **Menu bar app**: Create a macOS menu bar application
- **Mobile app**: Use Kivy or React Native for full mobile support
- **Web version**: Create a Progressive Web App (PWA)

## Author

Charlescmv

## Acknowledgments

- Based on the Pomodoro Technique by Francesco Cirillo
- Inspired by the need for a simple, cross-platform productivity tool
