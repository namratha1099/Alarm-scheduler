"""Set a one-time alarm that still goes off after the terminal is closed.

    python alarm.py 07:30
    python alarm.py "2027-01-02 07:30"
"""
import argparse
import subprocess
import sys
import time
import tkinter
import winsound
from datetime import datetime, timedelta
from pathlib import Path
from tkinter import messagebox

SOUND = r"C:\Windows\Media\Alarm01.wav"


def parse_time(text):
    """Turn "07:30" or "2027-01-02 07:30" into a date and time in the future."""
    now = datetime.now()
    try:
        clock = datetime.strptime(text, "%H:%M").time()
        when = datetime.combine(now.date(), clock)
        if when <= now:  # already passed today, so use tomorrow
            when += timedelta(days=1)
        return when
    except ValueError:
        pass  # not a plain time, so try a full date and time

    try:
        when = datetime.strptime(text, "%Y-%m-%d %H:%M")
    except ValueError:
        sys.exit('Use a time like 07:30 or a date and time like "2027-01-02 07:30".')
    if when <= now:
        sys.exit("That time has already passed.")
    return when


def start_in_background(when):
    """Start a second copy of this program that has no terminal window."""
    pythonw = Path(sys.executable).with_name("pythonw.exe")  # Python without a terminal
    script = Path(__file__).resolve()
    subprocess.Popen(
        [str(pythonw), str(script), "--wait", when.isoformat()],
        creationflags=subprocess.DETACHED_PROCESS,
    )


def wait_and_ring(when):
    """Check the clock every second, then ring. The background copy runs this."""
    while datetime.now() < when:
        time.sleep(1)

    try:
        # Play the sound on repeat while the pop-up is open.
        winsound.PlaySound(
            SOUND, winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_LOOP
        )
    except RuntimeError:
        pass  # no sound available, but still show the pop-up

    window = tkinter.Tk()
    window.withdraw()  # hide the empty main window; we only want the pop-up
    window.attributes("-topmost", True)  # show the pop-up above other windows
    messagebox.showinfo("Alarm", f"It is {when:%H:%M}!", parent=window)


def main():
    parser = argparse.ArgumentParser(description="Set a one-time alarm.")
    parser.add_argument("time", help='07:30 or "2027-01-02 07:30"')
    parser.add_argument("--wait", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()

    if args.wait:
        wait_and_ring(datetime.fromisoformat(args.time))
    else:
        when = parse_time(args.time)
        start_in_background(when)
        print(f"Alarm set for {when:%A, %Y-%m-%d at %H:%M}. You can close this window.")


if __name__ == "__main__":
    main()
