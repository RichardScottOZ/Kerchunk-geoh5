# Tests for kerchunk-geoh5

This directory contains unit tests for the kerchunk-geoh5 library.

## Running Tests

### Run all tests
```bash
python -m pytest tests/
```

### Run specific test file
```bash
python -m pytest tests/test_basic.py
```

### Run with coverage
```bash
python -m pytest --cov=kerchunk_geoh5 tests/
```

### Run individual test scripts
```bash
python tests/test_basic.py
python tests/test_reader.py
python tests/test_cloud.py
```

## Test Files

- `test_basic.py` - Basic imports and initialization tests
- `test_reader.py` - Geoh5Reader functionality tests
- `test_cloud.py` - CloudAccessor functionality tests

## Notes

- Some tests require dependencies to be installed
- Tests that require actual geoh5 files or cloud access are not included
- These are primarily unit tests for basic functionality
- Integration tests would require actual data files
