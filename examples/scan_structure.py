"""
Scanning example: Analyze geoh5 file structure.

This example shows how to:
1. Scan the complete file structure
2. Generate summary statistics
3. Find specific types of data (e.g., block models)
4. Export a structure report
"""

from kerchunk_geoh5 import DataNavigator, Geoh5Scanner, CloudAccessor

# Set up cloud access
cloud = CloudAccessor(profile="myprofile")
remote_options = cloud.get_remote_options()

# Initialize navigator
navigator = DataNavigator(
    "reference.json",
    remote_protocol="s3",
    remote_options=remote_options
)

# Initialize scanner
scanner = Geoh5Scanner(navigator)

# Get full structure
print("Scanning file structure...")
structure = scanner.scan_full_structure()

print(f"\nRoot groups: {structure['root_groups']}")
print(f"Geoscience groups: {structure['geoscience']['groups']}")

# Get summary statistics
stats = scanner.get_summary_statistics()
print(f"\nSummary Statistics:")
print(f"  Total data items: {stats['total_data_items']}")
print(f"  Valid data items: {stats['valid_data_items']}")
print(f"  Total objects: {stats['total_objects']}")
print(f"  Valid objects: {stats['valid_objects']}")
print(f"  Data size range: {stats['data_size_stats']['min']} - {stats['data_size_stats']['max']}")

# Find block models
print("\nSearching for block models...")
block_models = scanner.find_block_models()
print(f"Found {len(block_models['data_candidates'])} data candidates")
print(f"Found {len(block_models['block_model_objects'])} block model objects")

# Scan all data items
data_items = scanner.scan_data_items()
print(f"\nData items details:")
for i, item in enumerate(data_items[:5]):  # Show first 5
    if 'error' not in item:
        print(f"  {i+1}. UUID: {item['uuid']}")
        if item['data_info']:
            print(f"     Shape: {item['data_info']['shape']}, Size: {item['data_info']['size']}")

# Export full report
report = scanner.export_structure_report("structure_report.txt")
print("\nStructure report saved to structure_report.txt")
print(report)
