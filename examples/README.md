# Kerchunk-geoh5 Examples

This directory contains examples demonstrating how to use the kerchunk-geoh5 library.

## Examples Overview

### 1. basic_local_file.py
**Purpose**: Create a kerchunk reference for a local geoh5 file

The simplest use case - create a reference file from a local geoh5 file.

```bash
python basic_local_file.py
```

### 2. cloud_batch_processing.py
**Purpose**: Batch process multiple geoh5 files from S3

Demonstrates:
- Setting up cloud credentials
- Listing files in S3
- Creating references for multiple files
- Saving references

```bash
python cloud_batch_processing.py
```

### 3. navigate_and_extract.py
**Purpose**: Navigate and extract data from a geoh5 file

Demonstrates:
- Opening kerchunk references
- Navigating data structure
- Finding block models
- Extracting specific arrays
- Reading metadata

```bash
python navigate_and_extract.py
```

### 4. scan_structure.py
**Purpose**: Analyze geoh5 file structure

Demonstrates:
- Full structure scanning
- Summary statistics
- Finding specific data types
- Generating reports

```bash
python scan_structure.py
```

### 5. complete_workflow.py
**Purpose**: End-to-end workflow from S3 file to analysis

Demonstrates a complete workflow:
1. Create kerchunk reference from S3
2. Navigate structure
3. Find block models
4. Extract and analyze data
5. Generate statistics and histograms
6. Export reports

```bash
python complete_workflow.py
```

## Configuration

Most examples require configuration:

1. **AWS Credentials**: Set up `~/.aws/credentials` with appropriate profiles
2. **File Paths**: Update paths to point to your geoh5 files
3. **S3 Buckets**: Update bucket names and paths

## Prerequisites

```bash
# Install the library
pip install -e ..

# For visualization examples (if using PyVista)
pip install -e "..[viz]"
```

## Example Workflow

A typical workflow might look like:

1. **Create References** (once)
   ```bash
   python cloud_batch_processing.py
   ```

2. **Explore Structure** (understand the data)
   ```bash
   python scan_structure.py
   ```

3. **Extract and Analyze** (work with the data)
   ```bash
   python navigate_and_extract.py
   ```

## Adapting Examples

To adapt these examples for your use case:

1. Update file paths and S3 locations
2. Modify AWS profile names
3. Adjust data size thresholds for your data
4. Add your own analysis logic

## Notes

- Examples use placeholder paths - update with your actual data locations
- Cloud examples require valid AWS credentials
- Some examples expect specific data structures (e.g., block models)
- Error handling is minimal for clarity - add as needed for production use
