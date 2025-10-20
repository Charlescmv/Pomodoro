# Using Pomodoro Timer on iOS with Pythonista

This guide shows you how to use the Pomodoro Timer on your iPhone or iPad using the Pythonista app.

## Prerequisites

1. Install [Pythonista 3](https://apps.apple.com/us/app/pythonista-3/id1085978097) from the App Store
2. Have the `pomodoro.py` file from this repository

## Installation Methods

### Method 1: Direct Copy (Easiest)

1. Open the `pomodoro.py` file on your computer
2. Select all text (Cmd+A) and copy (Cmd+C)
3. On your iOS device, open Pythonista 3
4. Tap the **+** button to create a new file
5. Name it `pomodoro.py`
6. Tap the new file to open it
7. Long-press in the editor and select **Paste**
8. Tap the **▶** (play) button to run

### Method 2: Via iCloud

1. Save `pomodoro.py` to your iCloud Drive on your Mac
2. On your iOS device, open Files app
3. Navigate to the file in iCloud Drive
4. Tap **Share** → **Copy to Pythonista**
5. Open Pythonista and find the copied file
6. Tap the file and then tap **▶** to run

### Method 3: Via Email or AirDrop

1. Email the `pomodoro.py` file to yourself or AirDrop it to your iOS device
2. Open the attachment
3. Tap **Share** → **Copy to Pythonista**
4. Open Pythonista and run the file

## Running the Timer

### Basic Usage

1. Open Pythonista 3
2. Tap on `pomodoro.py`
3. Tap the **▶ (Play)** button at the top
4. The timer will start with default settings

### Custom Settings

To customize the timer, you need to edit the script or pass arguments:

**Option 1: Edit the main() call**

At the bottom of the script, change:

```python
if __name__ == "__main__":
    main()
```

to:

```python
if __name__ == "__main__":
    import sys
    sys.argv = ['pomodoro.py', '-w', '30', '-s', '10']  # 30 min work, 10 min break
    main()
```

**Option 2: Use Pythonista's console**

1. Tap the **≡** (menu) icon
2. Select **Console**
3. Type: `python pomodoro.py -w 30 -s 10`

## Creating a Home Screen Shortcut

Make the Pomodoro timer easily accessible:

1. Open the script in Pythonista
2. Tap the **wrench** icon (top right)
3. Select **Home Screen**
4. Choose an icon and name
5. Tap **Add**
6. The shortcut will appear on your home screen

## iOS-Specific Features

### Notifications

The basic version uses console output. For better iOS integration, you can enhance it:

```python
# Add to the top of the script
try:
    import notification
    has_notification = True
except ImportError:
    has_notification = False

# Modify the notify method
def notify(self, title, message):
    if has_notification:  # Pythonista on iOS
        notification.schedule(message, title=title, sound_name='default')
    elif self.platform == "Darwin":  # macOS
        # existing macOS code
        pass
```

### Background Running

Note: Pythonista scripts don't run in the background when you switch apps. For true background operation:

1. Consider using iOS Shortcuts app to create recurring reminders
2. Keep Pythonista in the foreground while the timer runs
3. Use "Guided Access" to lock the screen to Pythonista

## Widgets (Pythonista 3)

You can create a Today Widget for quick access:

1. Run the Pomodoro script
2. Use Pythonista's widget feature to add it to Today View
3. Access from any screen by swiping right

## Tips for iOS

1. **Keep screen awake**: In Pythonista settings, enable "Keep Screen Awake" when scripts are running
2. **Disable Auto-Lock**: Settings → Display & Brightness → Auto-Lock → Never (while using timer)
3. **Do Not Disturb**: Enable DND during focus sessions
4. **Low Power Mode**: Disable for consistent notifications

## Troubleshooting

### Script won't run
- Ensure you copied the complete script
- Check for any copy/paste formatting issues
- Try creating a new file and re-pasting

### No notifications
- Pythonista needs to be the active app
- Check Pythonista notification permissions in iOS Settings
- Consider adding the Pythonista notification module code (above)

### Timer stops when switching apps
- This is normal iOS behavior
- Keep Pythonista in the foreground
- Use Guided Access to prevent accidental app switching

## Alternative: Using a-Shell

If you prefer a more traditional terminal experience:

1. Install [a-Shell](https://apps.apple.com/us/app/a-shell/id1473805438) (free) or a-Shell Mini
2. Transfer the `pomodoro.py` file to a-Shell's file system
3. Run: `python pomodoro.py`

## Sync with Mac

Use iCloud to sync your Pomodoro timer settings:

1. Save the script to iCloud Drive
2. Edit on either Mac or iOS
3. Changes sync automatically
4. Run the same script on both platforms

## Example Configurations

### Quick Pomodoro (15 min)
```python
sys.argv = ['pomodoro.py', '-w', '15', '-s', '3', '-l', '10']
```

### Extended Focus (50 min)
```python
sys.argv = ['pomodoro.py', '-w', '50', '-s', '10', '-l', '20']
```

### Testing (1 min)
```python
sys.argv = ['pomodoro.py', '-w', '1', '-s', '1', '-l', '2']
```

## Resources

- [Pythonista Documentation](http://omz-software.com/pythonista/docs/)
- [Pythonista Forum](https://forum.omz-software.com/)
- [iOS Shortcuts Gallery](https://www.icloud.com/shortcuts/)

## Need Help?

If you encounter issues:
1. Check the Pythonista console for error messages
2. Verify Python version (should be 3.6+)
3. Make sure the script is complete and unmodified
4. Try the testing configuration to verify basic functionality
