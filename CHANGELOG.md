# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2024-01-11

### Added
- Initial release of kerchunk-geoh5 library
- `Geoh5Reader` class for creating kerchunk references from geoh5 files
- `CloudAccessor` class for managing cloud storage credentials and access
- `DataNavigator` class for navigating zarr-backed geoh5 data structures
- `Geoh5Scanner` class for analyzing geoh5 file structure
- Support for local and S3-stored geoh5 files
- Batch processing capabilities for multiple files
- Block model detection and analysis tools
- Comprehensive documentation and examples
- Unit tests for core functionality
- Five example scripts demonstrating library usage
- MIT license

### Features
- Create kerchunk references for efficient cloud access
- Navigate HDF5/geoh5 structures via zarr
- Extract and analyze geoscience data
- AWS S3 integration with credential management
- Search data by size and characteristics
- Generate structure reports
- Support for block model workflows

### Documentation
- Comprehensive README with quick start guide
- API reference documentation
- Example scripts for common use cases
- Contributing guidelines
- Test suite with coverage

[0.1.0]: https://github.com/RichardScottOZ/Kerchunk-geoh5/releases/tag/v0.1.0
