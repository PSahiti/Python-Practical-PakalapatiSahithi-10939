# Name:Pakalapati Sahithi
# Roll No: 10939
# Unit: 4
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

"""
Creates server.log, analyses it, writes report.txt and appends to audit.txt.
Uses file modes w, r and a with context managers (with statement).
"""

from collections import Counter
from datetime import datetime

LOG_FILE = "server.log"
REPORT_FILE = "report.txt"
AUDIT_FILE = "audit.txt"


def create_log_file():
    """Write 24 sample log lines using mode 'w'."""
    entries = [
        ("INFO", "Server started successfully"),
        ("INFO", "User login successful"),
        ("WARNING", "Disk usage above 80 percent"),
        ("INFO", "Database connection established"),
        ("ERROR", "Failed to load configuration file"),
        ("INFO", "User login successful"),
        ("WARNING", "Memory usage is high"),
        ("ERROR", "Database connection timeout"),
        ("INFO", "Request processed successfully"),
        ("INFO", "User logout successful"),
        ("WARNING", "Slow response from payment service"),
        ("ERROR", "Payment service connection failed"),
    ]
    with open(LOG_FILE, "w") as f:
        for i in range(24):
            level, message = entries[i % len(entries)]
            time = f"2026-12-18 10:{i:02d}:{(i * 7) % 60:02d}"
            f.write(f"{time} | {level} | {message}\n")
    print(f"Created {LOG_FILE}")


def analyse_log():
    """Read the log using mode 'r' and collect statistics."""
    line_count = word_count = char_count = 0
    levels = Counter()
    message_words = Counter()

    with open(LOG_FILE, "r") as f:
        for line in f:
            line_count += 1
            word_count += len(line.split())
            char_count += len(line)

            parts = line.strip().split(" | ")           # time | level | message
            levels[parts[1]] += 1
            for word in parts[2].lower().split():
                message_words[word] += 1

    return line_count, word_count, char_count, levels, message_words


def write_report(line_count, word_count, char_count, levels, message_words):
    """Write the formatted report using mode 'w'."""
    with open(REPORT_FILE, "w") as f:
        f.write("=" * 40 + "\n")
        f.write("        SERVER LOG REPORT\n")
        f.write("=" * 40 + "\n")
        f.write(f"Total lines      : {line_count}\n")
        f.write(f"Total words      : {word_count}\n")
        f.write(f"Total characters : {char_count}\n\n")
        f.write("Severity counts:\n")
        for level in ("INFO", "WARNING", "ERROR"):
            f.write(f"  {level:<8}: {levels[level]}\n")
        f.write("\nTop 5 most frequent words in messages:\n")
        for rank, (word, count) in enumerate(message_words.most_common(5), start=1):
            f.write(f"  {rank}. {word:<12} {count}\n")
    print(f"Created {REPORT_FILE}")


def write_audit():
    """Append a timestamp using mode 'a' (older entries are kept)."""
    with open(AUDIT_FILE, "a") as f:
        f.write(f"Log analysis executed at {datetime.now():%Y-%m-%d %H:%M:%S}\n")
    print(f"Appended to {AUDIT_FILE}")


def main():
    create_log_file()
    results = analyse_log()
    write_report(*results)
    write_audit()

    print("\n----- Report preview -----")
    with open(REPORT_FILE, "r") as f:
        print(f.read())


main()
