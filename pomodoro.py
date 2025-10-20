#!/usr/bin/env python3
"""
Cross-platform Pomodoro Timer
Works on macOS, iOS (via Pythonista), Linux, and Windows
"""

import time
import sys
import platform
import subprocess
import argparse
from datetime import datetime, timedelta


class PomodoroTimer:
    """A cross-platform Pomodoro timer with native notifications"""

    def __init__(self, work_duration=25, short_break=5, long_break=15, cycles=4):
        """
        Initialize the Pomodoro timer

        Args:
            work_duration (int): Work session duration in minutes
            short_break (int): Short break duration in minutes
            long_break (int): Long break duration in minutes
            cycles (int): Number of cycles before a long break
        """
        self.work_duration = work_duration
        self.short_break = short_break
        self.long_break = long_break
        self.cycles = cycles
        self.current_cycle = 0
        self.platform = platform.system()

    def notify(self, title, message):
        """
        Send a platform-specific notification

        Args:
            title (str): Notification title
            message (str): Notification message
        """
        try:
            if self.platform == "Darwin":  # macOS
                # Use osascript for native macOS notifications
                script = f'display notification "{message}" with title "{title}" sound name "Glass"'
                subprocess.run(["osascript", "-e", script], check=False)
            elif self.platform == "Linux":
                # Use notify-send on Linux
                subprocess.run(["notify-send", title, message], check=False)
            elif self.platform == "Windows":
                # Use PowerShell for Windows notifications
                ps_script = f'''
                [Windows.UI.Notifications.ToastNotificationManager, Windows.UI.Notifications, ContentType = WindowsRuntime] > $null
                $Template = [Windows.UI.Notifications.ToastNotificationManager]::GetTemplateContent([Windows.UI.Notifications.ToastTemplateType]::ToastText02)
                $RawXml = [xml] $Template.GetXml()
                ($RawXml.toast.visual.binding.text|where {{$_.id -eq "1"}}).AppendChild($RawXml.CreateTextNode("{title}")) > $null
                ($RawXml.toast.visual.binding.text|where {{$_.id -eq "2"}}).AppendChild($RawXml.CreateTextNode("{message}")) > $null
                $SerializedXml = New-Object Windows.Data.Xml.Dom.XmlDocument
                $SerializedXml.LoadXml($RawXml.OuterXml)
                $Toast = [Windows.UI.Notifications.ToastNotification]::new($SerializedXml)
                $Toast.Tag = "Pomodoro"
                $Toast.Group = "Pomodoro"
                $Notifier = [Windows.UI.Notifications.ToastNotificationManager]::CreateToastNotifier("Pomodoro Timer")
                $Notifier.Show($Toast);
                '''
                subprocess.run(["powershell", "-Command", ps_script], check=False)
        except Exception as e:
            # Fallback to console output if notifications fail
            print(f"\n{'='*50}")
            print(f"  {title}")
            print(f"  {message}")
            print(f"{'='*50}\n")

    def play_sound(self):
        """Play a sound alert (platform-specific)"""
        try:
            if self.platform == "Darwin":  # macOS
                subprocess.run(["afplay", "/System/Library/Sounds/Glass.aiff"], check=False)
            elif self.platform == "Linux":
                # Try common sound players on Linux
                for player in ["paplay", "aplay"]:
                    try:
                        subprocess.run([player, "/usr/share/sounds/freedesktop/stereo/complete.oga"],
                                     check=False, timeout=2)
                        break
                    except (FileNotFoundError, subprocess.TimeoutExpired):
                        continue
        except Exception:
            # If sound fails, just continue
            print("\a")  # Terminal bell as fallback

    def format_time(self, seconds):
        """Format seconds into MM:SS format"""
        mins, secs = divmod(int(seconds), 60)
        return f"{mins:02d}:{secs:02d}"

    def countdown(self, duration_minutes, session_type):
        """
        Run a countdown timer

        Args:
            duration_minutes (int): Duration in minutes
            session_type (str): Type of session (Work, Short Break, Long Break)
        """
        total_seconds = duration_minutes * 60
        end_time = datetime.now() + timedelta(seconds=total_seconds)

        print(f"\n{'='*50}")
        print(f"  {session_type} - {duration_minutes} minutes")
        print(f"  Started at: {datetime.now().strftime('%H:%M:%S')}")
        print(f"  Will end at: {end_time.strftime('%H:%M:%S')}")
        print(f"{'='*50}\n")

        try:
            while total_seconds > 0:
                mins, secs = divmod(total_seconds, 60)
                time_str = f"{mins:02d}:{secs:02d}"

                # Clear line and print countdown
                print(f"\r  Time remaining: {time_str}  ", end='', flush=True)

                time.sleep(1)
                total_seconds -= 1

            print(f"\r  Time remaining: 00:00  ")
            print(f"\n  {session_type} completed! ")

            # Send notification and play sound
            self.notify(
                "Pomodoro Timer",
                f"{session_type} completed!"
            )
            self.play_sound()

        except KeyboardInterrupt:
            print("\n\n  Timer interrupted by user.")
            raise

    def start(self):
        """Start the Pomodoro timer cycles"""
        print("\n" + "="*50)
        print("  POMODORO TIMER")
        print("="*50)
        print(f"  Platform: {self.platform}")
        print(f"  Work: {self.work_duration} min")
        print(f"  Short break: {self.short_break} min")
        print(f"  Long break: {self.long_break} min")
        print(f"  Cycles before long break: {self.cycles}")
        print("="*50)
        print("\n  Press Ctrl+C to stop at any time\n")

        try:
            while True:
                self.current_cycle += 1

                # Work session
                print(f"\n  Cycle {self.current_cycle}")
                self.countdown(self.work_duration, "Work Session")

                # Determine break type
                if self.current_cycle % self.cycles == 0:
                    # Long break after completing all cycles
                    input("\n  Press Enter to start long break...")
                    self.countdown(self.long_break, "Long Break")
                    print("\n  Cycle set completed! Starting new set...\n")
                else:
                    # Short break
                    input("\n  Press Enter to start short break...")
                    self.countdown(self.short_break, "Short Break")

                input("\n  Press Enter to start next work session...")

        except KeyboardInterrupt:
            print("\n\n" + "="*50)
            print(f"  Pomodoro session ended")
            print(f"  Completed {self.current_cycle} cycles")
            print("="*50 + "\n")
            sys.exit(0)


def main():
    """Main entry point for the Pomodoro timer"""
    parser = argparse.ArgumentParser(
        description="Cross-platform Pomodoro Timer for macOS, iOS, Linux, and Windows"
    )
    parser.add_argument(
        "-w", "--work",
        type=int,
        default=25,
        help="Work session duration in minutes (default: 25)"
    )
    parser.add_argument(
        "-s", "--short-break",
        type=int,
        default=5,
        help="Short break duration in minutes (default: 5)"
    )
    parser.add_argument(
        "-l", "--long-break",
        type=int,
        default=15,
        help="Long break duration in minutes (default: 15)"
    )
    parser.add_argument(
        "-c", "--cycles",
        type=int,
        default=4,
        help="Number of cycles before long break (default: 4)"
    )

    args = parser.parse_args()

    # Create and start the timer
    timer = PomodoroTimer(
        work_duration=args.work,
        short_break=args.short_break,
        long_break=args.long_break,
        cycles=args.cycles
    )

    timer.start()


if __name__ == "__main__":
    main()
