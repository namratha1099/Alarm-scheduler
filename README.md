# Alarm Scheduler

A small Python script that sets a one-time alarm on Windows. The alarm still goes off after the terminal is closed.

Uploaded to GitHub using the Claude CLI (Claude Code).

## Usage

```
python alarm.py 13:20                  # next 1:20 PM
python alarm.py "2027-01-02 07:30"     # specific date and time
python alarm.py --help
```

Times use the 24-hour format and your PC's local time.

## Requirements

- Windows
- Python 3 (standard library only)

## Limitations

- The alarm is cancelled if you restart, shut down or sign out.
- It does not wake a sleeping PC.
