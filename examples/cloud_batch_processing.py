"""
S3 example: Create kerchunk references for geoh5 files stored in S3.

This example shows how to:
1. Set up cloud credentials
2. List files in S3
3. Create references for cloud-stored files
4. Save references for later use
"""

from kerchunk_geoh5 import Geoh5Reader, CloudAccessor

# Initialize cloud accessor with AWS profile
cloud = CloudAccessor(profile="myprofile")

# Or use direct credentials
# cloud = CloudAccessor(credentials={
#     'AWS_ACCESS_KEY_ID': 'your_key',
#     'AWS_SECRET_ACCESS_KEY': 'your_secret'
# })

# List geoh5 files in bucket
files = cloud.list_files("my-bucket", prefix="data/geoh5/", pattern="*.geoh5")
print(f"Found {len(files)} geoh5 files")

# Initialize reader
reader = Geoh5Reader(inline_threshold=100)

# Get storage options for cloud access
storage_options = cloud.get_storage_options()

# Create references for all files
references = reader.create_references_batch(files, storage_options=storage_options)

# Save each reference
for i, (file, ref) in enumerate(zip(files, references)):
    if ref:
        output_path = f"output/reference_{i}.json"
        reader.save_reference(ref, output_path)
        print(f"Created reference for {file}")
    else:
        print(f"Failed to create reference for {file}")
