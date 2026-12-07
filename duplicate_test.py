from pathlib import Path
# Locate the Documents folder
incoming = Path("duplicate_test/incoming")

# The filename we want to use
destination = incoming / "report.pdf"

#Start counting
counter = 1

# Check if the filename already exists
while destination.exists():
    new_name = f"report_{counter}.pdf"
    destination = incoming / new_name
    counter += 1

    print(f"Available filename: {destination.name}") 