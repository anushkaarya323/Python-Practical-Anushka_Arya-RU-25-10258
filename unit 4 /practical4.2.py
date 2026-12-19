
import re
from collections import Counter
from datetime import datetime

# 1. Create server log file
logs = [
    "2026-12-19 09:00:01 INFO Server started successfully",
    "2026-12-19 09:01:02 INFO User login successful",
    "2026-12-19 09:02:03 WARNING High memory usage detected",
    "2026-12-19 09:03:04 ERROR Database connection failed",
    "2026-12-19 09:04:05 INFO Request processed successfully",
    "2026-12-19 09:05:06 INFO Server running normally",
    "2026-12-19 09:06:07 WARNING CPU usage is high",
    "2026-12-19 09:07:08 ERROR File not found",
    "2026-12-19 09:08:09 INFO User logout successful",
    "2026-12-19 09:09:10 INFO Database connected",
    "2026-12-19 09:10:11 WARNING Disk space running low",
    "2026-12-19 09:11:12 ERROR Network connection failed",
    "2026-12-19 09:12:13 INFO Backup completed successfully",
    "2026-12-19 09:13:14 INFO Server running normally",
    "2026-12-19 09:14:15 WARNING Memory usage is high",
    "2026-12-19 09:15:16 ERROR Authentication failed",
    "2026-12-19 09:16:17 INFO User login successful",
    "2026-12-19 09:17:18 INFO Request processed successfully",
    "2026-12-19 09:18:19 WARNING Server response delayed",
    "2026-12-19 09:19:20 ERROR Database connection failed"
]

with open("server.log", "w") as f:
    f.write("\n".join(logs))

# 2. Read log file
with open("server.log", "r") as f:
    content = f.read()

lines = content.splitlines()

total_lines = len(lines)
total_words = len(content.split())
total_chars = len(content)

# 3. Count severity levels
severity = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

for line in lines:
    for level in severity:
        if re.search(r"\b" + level + r"\b", line):
            severity[level] += 1

# 4. Find top 5 frequent words
words = re.findall(r"\b[a-zA-Z]+\b", content.lower())

stop_words = {"info", "warning", "error"}
words = [w for w in words if w not in stop_words]

top_words = Counter(words).most_common(5)

# 5. Write report
with open("report.txt", "w") as f:
    f.write("SERVER LOG ANALYSIS REPORT\n")
    f.write("==========================\n")
    f.write(f"Total Lines: {total_lines}\n")
    f.write(f"Total Words: {total_words}\n")
    f.write(f"Total Characters: {total_chars}\n")

    f.write("\nSeverity Count:\n")
    for level, count in severity.items():
        f.write(f"{level}: {count}\n")

    f.write("\nTop 5 Frequent Words:\n")
    for word, count in top_words:
        f.write(f"{word}: {count}\n")

# 6. Append timestamp to audit file
with open("audit.txt", "a") as f:
    f.write(
        "Execution Time: "
        + str(datetime.now())
        + "\n"
    )

print("Log analysis completed!")
print("Check server.log, report.txt and audit.txt")
