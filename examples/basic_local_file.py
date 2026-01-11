"""
Basic example: Create kerchunk reference for a local geoh5 file.

This example demonstrates the simplest use case of the kerchunk-geoh5 library.
"""

from kerchunk_geoh5 import Geoh5Reader

# Initialize reader
reader = Geoh5Reader(inline_threshold=100)

# Create reference for a local file
reference = reader.create_reference("path/to/file.geoh5")

# Save reference to JSON
reader.save_reference(reference, "output/reference.json")

print("Reference created successfully!")
print(f"Reference contains {len(reference.get('refs', {}))} references")
