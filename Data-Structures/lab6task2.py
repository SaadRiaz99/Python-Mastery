

from collections import deque

printer_queue = deque()

# Add 5 printing jobs
jobs = [
    ("Assignment.pdf", 10),
    ("Report.docx", 15),
    ("Notes.pdf", 5),
    ("Project.pdf", 20),
    ("Resume.pdf", 3)
]

for filename, pages in jobs:
    printer_queue.append({
        "file": filename,
        "pages": pages
    })

print("5 Printing Jobs Added!")

total_pages = 0

# Print jobs one by one
while printer_queue:

    job = printer_queue.popleft()

    print(f"\nPrinting: {job['file']}")
    print(f"Pages: {job['pages']}")

    total_pages += job["pages"]

    print(f"Total Pages Printed: {total_pages}")

    print("\nWaiting Jobs:")

    if len(printer_queue) == 0:
        print("No waiting jobs.")
    else:
        for waiting_job in printer_queue:
            print(
                waiting_job["file"],
                "-",
                waiting_job["pages"],
                "pages"
            )

print("\nAll printing jobs completed!")
print("Final Total Pages:", total_pages)
