"""
Navigation example: Explore and extract data from a geoh5 file.

This example demonstrates how to:
1. Open a kerchunk reference
2. Navigate the data structure
3. Extract specific data arrays
4. Search for data by characteristics
"""

from kerchunk_geoh5 import DataNavigator, CloudAccessor

# Set up cloud access (if needed)
cloud = CloudAccessor(profile="myprofile")
remote_options = cloud.get_remote_options()

# Initialize navigator with reference file
navigator = DataNavigator(
    "reference.json",
    remote_protocol="s3",
    remote_options=remote_options
)

# List top-level groups
print("Root groups:", navigator.list_groups())

# Get geoscience structure
structure = navigator.get_geoscience_structure()
print(f"Found {len(structure['data_items'])} data items")
print(f"Found {len(structure['objects'])} objects")

# Find block model data (typically 10k-20k elements)
block_models = navigator.find_data_by_shape(min_size=10000, max_size=20000)
print(f"\nFound {len(block_models)} potential block models:")
for bm in block_models:
    print(f"  - {bm['path']}: shape={bm['shape']}, size={bm['size']}")

# Extract specific data
if block_models:
    first_model = block_models[0]
    data = navigator.get_data(first_model['path'])
    print(f"\nExtracted data: shape={data.shape}, dtype={data.dtype}")
    print(f"  Min: {data.min()}, Max: {data.max()}, Mean: {data.mean()}")

# Get attributes for a node
try:
    attrs = navigator.get_attributes("GEOSCIENCE")
    print(f"\nGEOSCIENCE attributes: {attrs}")
except:
    print("\nNo attributes found")
