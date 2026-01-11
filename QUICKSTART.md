# Quick Start Guide

Get started with kerchunk-geoh5 in 5 minutes!

## Installation

```bash
git clone https://github.com/RichardScottOZ/Kerchunk-geoh5.git
cd Kerchunk-geoh5
pip install -e .
```

## Basic Usage

### 1. Create a Reference (Local File)

```python
from kerchunk_geoh5 import Geoh5Reader

reader = Geoh5Reader()
reference = reader.create_reference("my_file.geoh5")
reader.save_reference(reference, "my_reference.json")
```

### 2. Create a Reference (S3 File)

```python
from kerchunk_geoh5 import Geoh5Reader, CloudAccessor

# Setup cloud access
cloud = CloudAccessor(profile="myprofile")

# Create reference
reader = Geoh5Reader()
reference = reader.create_reference(
    "s3://my-bucket/file.geoh5",
    storage_options=cloud.get_storage_options()
)
reader.save_reference(reference, "s3_reference.json")
```

### 3. Navigate the Data

```python
from kerchunk_geoh5 import DataNavigator

# Open reference
nav = DataNavigator("my_reference.json")

# Explore structure
print(nav.list_groups())
print(nav.get_geoscience_structure())

# Find block models
models = nav.find_data_by_shape(min_size=10000, max_size=20000)
print(f"Found {len(models)} block models")
```

### 4. Extract and Analyze Data

```python
# Get data from first block model
if models:
    data = nav.get_data(models[0]['path'])
    print(f"Shape: {data.shape}")
    print(f"Mean: {data.mean():.2f}")
    print(f"Range: [{data.min():.2f}, {data.max():.2f}]")
```

### 5. Scan Structure

```python
from kerchunk_geoh5 import Geoh5Scanner

scanner = Geoh5Scanner(nav)
stats = scanner.get_summary_statistics()
print(stats)

# Generate report
scanner.export_structure_report("structure.txt")
```

## Common Workflows

### Batch Process S3 Files

```python
from kerchunk_geoh5 import Geoh5Reader, CloudAccessor

cloud = CloudAccessor(profile="myprofile")
files = cloud.list_files("my-bucket", prefix="data/", pattern="*.geoh5")

reader = Geoh5Reader()
for i, file in enumerate(files):
    ref = reader.create_reference(file, cloud.get_storage_options())
    reader.save_reference(ref, f"reference_{i}.json")
```

### Find All Block Models

```python
from kerchunk_geoh5 import DataNavigator, Geoh5Scanner

nav = DataNavigator("reference.json")
scanner = Geoh5Scanner(nav)
block_models = scanner.find_block_models()

for model in block_models['data_candidates']:
    print(f"Path: {model['path']}")
    print(f"Size: {model['size']}")
```

## Next Steps

- Check out [examples/](examples/) for complete workflows
- Read the [API documentation](README.md#api-reference)
- See [INSTALL.md](INSTALL.md) for advanced installation options
- Review [examples/complete_workflow.py](examples/complete_workflow.py) for end-to-end usage

## Need Help?

- Check the [README](README.md) for full documentation
- Review [examples](examples/) for working code
- Open an issue on GitHub
