# file_challenge.py
import os

filename = input("Enter the filename to read (default: input.txt): ").strip() or "input.txt"

# If the file doesn't exist, create it with sample content
if not os.path.exists(filename):
    sample = "Hello world\nThis is a sample file.\n"
    with open(filename, "w") as f:
        f.write(sample)
    print(f"ℹ️ '{filename}' didn't exist, so I created it with sample content.")

# Read the file
with open(filename, "r") as infile:
    content = infile.read()
    print("\n--- Original Content ---")
    print(content)

# Modify (uppercase) and write to a new file
outname = f"modified_{os.path.basename(filename)}"
with open(outname, "w") as outfile:
    outfile.write(content.upper())

print(f"\n✅ Modified content written to {outname}")
