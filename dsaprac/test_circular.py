#!/usr/bin/env python3
"""Test circular reference in FileSystem"""

from takeofftakeoff import FileSystem

# Create a file system
fs = FileSystem()

# Add some normal files
fs.add_folder("/documents", 0)
fs.add_folder("/documents/file1.txt", 1000)
fs.add_folder("/documents/file2.txt", 2000)

print("Before circular reference:")
print("Documents size:", fs.calculate_size("/documents"))

# Create a circular reference by making a directory contain itself
# This simulates something like: ln -s /documents /documents/self
fs.structure["documents"]["self"] = fs.structure["documents"]

print("\nAfter creating circular reference:")
try:
    # This should cause infinite recursion without circular reference detection
    size = fs.calculate_size("/documents")
    print("Documents size:", size)
except RecursionError as e:
    print("RecursionError caught:", str(e))

# Test with the fixed version that has circular reference detection
print("\nTesting with circular reference detection:")
size = fs.calculate_size("/documents")
print("Documents size (with detection):", size)
