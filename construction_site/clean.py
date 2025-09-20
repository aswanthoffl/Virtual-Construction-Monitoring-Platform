filename = "construction_site/__init__.py"

# Read the file as binary
with open(filename, 'rb') as f:
    content = f.read()

print(f"Original content: {content}")

# Remove any non-UTF-8 bytes (keep only ASCII-safe bytes)
clean_content = content.decode('utf-8', errors='ignore').encode('utf-8')

print(f"Cleaned content: {clean_content}")

# Write back the cleaned content (should be empty for __init__.py)
with open(filename, 'wb') as f:
    f.write(clean_content)

print(f"Cleaned {filename}")