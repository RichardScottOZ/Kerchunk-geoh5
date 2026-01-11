"""
Test Geoh5Reader functionality.
"""

import json
import tempfile
from pathlib import Path


def test_save_and_load_reference():
    """Test saving and loading reference files."""
    from kerchunk_geoh5 import Geoh5Reader
    
    reader = Geoh5Reader()
    
    # Create a dummy reference
    test_ref = {
        "version": 1,
        "refs": {
            ".zgroup": '{"zarr_format":2}',
            ".zattrs": '{}'
        }
    }
    
    # Save to temp file
    with tempfile.TemporaryDirectory() as tmpdir:
        output_path = Path(tmpdir) / "test_ref.json"
        reader.save_reference(test_ref, output_path)
        
        # Verify file exists
        assert output_path.exists()
        
        # Load back
        loaded_ref = reader.load_reference(output_path)
        assert loaded_ref == test_ref


def test_batch_processing_error_handling():
    """Test batch processing with error handling."""
    from kerchunk_geoh5 import Geoh5Reader
    
    reader = Geoh5Reader()
    
    # Process non-existent files (should handle gracefully)
    fake_files = ["nonexistent1.geoh5", "nonexistent2.geoh5"]
    
    # This should not raise an exception
    references = reader.create_references_batch(fake_files)
    
    # Should return list with None values (errors)
    assert len(references) == 2
    assert all(ref is None for ref in references)


if __name__ == "__main__":
    test_save_and_load_reference()
    test_batch_processing_error_handling()
    print("All reader tests passed!")
