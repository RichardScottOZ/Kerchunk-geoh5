# Installation Guide

This guide provides detailed instructions for installing kerchunk-geoh5.

## Requirements

- Python 3.8 or higher
- pip (Python package installer)

## Basic Installation

### Install from source (recommended for development)

```bash
# Clone the repository
git clone https://github.com/RichardScottOZ/Kerchunk-geoh5.git
cd Kerchunk-geoh5

# Install in editable mode
pip install -e .
```

## Optional Dependencies

### For geoh5py support
If you want to directly work with geoh5 files (not just references):

```bash
pip install -e ".[geoh5py]"
```

### For visualization support
If you want to use PyVista for 3D visualization:

```bash
pip install -e ".[viz]"
```

### For all optional dependencies

```bash
pip install -e ".[all]"
```

### For development

```bash
pip install -e ".[dev]"
```

## Dependencies

### Core Dependencies
These are installed automatically:
- `numpy>=1.20.0` - Array operations
- `zarr>=2.8.0` - Chunked array storage
- `fsspec>=0.8.7` - Unified filesystem interface
- `s3fs>=0.5.2` - S3 filesystem interface
- `h5py>=3.0.0` - HDF5 file interface
- `kerchunk>=0.0.7` - Reference file creation

### Optional Dependencies
These must be installed separately:
- `geoh5py` - Direct geoh5 file reading
- `pyvista` - 3D visualization
- `matplotlib` - 2D plotting
- `pandas` - Data analysis

## Verifying Installation

After installation, verify it works:

```python
import kerchunk_geoh5
print(f"kerchunk-geoh5 version: {kerchunk_geoh5.__version__}")

# Test imports
from kerchunk_geoh5 import Geoh5Reader, CloudAccessor, DataNavigator, Geoh5Scanner
print("All imports successful!")
```

## Troubleshooting

### Import errors
If you get import errors, ensure all dependencies are installed:
```bash
pip install -r requirements.txt
```

### Missing kerchunk
If kerchunk is not found, you may need the specific fork:
```bash
pip install git+https://github.com/RichardScottOZ/kerchunk.git
```

### S3 access issues
Ensure you have AWS credentials configured:
```bash
# Check credentials file exists
cat ~/.aws/credentials
```

### Permission errors on Windows
On Windows, you may need to run your terminal as Administrator.

## Uninstallation

To remove kerchunk-geoh5:

```bash
pip uninstall kerchunk-geoh5
```

## Next Steps

After installation:
1. Check out the [examples](examples/) directory
2. Read the [README](README.md) for usage guide
3. Review the [API documentation](README.md#api-reference)
4. Try the [quick start examples](README.md#quick-start)
