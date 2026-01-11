"""
Geoh5Reader: Read geoh5 files and generate kerchunk references.
"""

import json
from typing import Union, Dict, Any, Optional
from pathlib import Path

import fsspec
from kerchunk.hdf import SingleHdf5ToZarr


class Geoh5Reader:
    """
    Read geoh5 files and generate kerchunk reference files.
    
    This class provides a high-level interface for creating kerchunk references
    from geoh5/Geoscience Analyst files, which are HDF5-based.
    
    Attributes:
        inline_threshold (int): Size threshold in bytes for inlining data in references
    """
    
    def __init__(self, inline_threshold: int = 100):
        """
        Initialize the Geoh5Reader.
        
        Args:
            inline_threshold: Size threshold in bytes for inlining small data
                             chunks directly in the reference file
        """
        self.inline_threshold = inline_threshold
    
    def create_reference(
        self,
        file_path: Union[str, Path],
        storage_options: Optional[Dict[str, Any]] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """
        Create a kerchunk reference from a geoh5 file.
        
        Args:
            file_path: Path to the geoh5 file (local or remote URL)
            storage_options: Options for fsspec file access (e.g., S3 credentials)
            **kwargs: Additional arguments passed to SingleHdf5ToZarr
            
        Returns:
            Dictionary containing the kerchunk reference specification
            
        Example:
            >>> reader = Geoh5Reader()
            >>> ref = reader.create_reference("s3://bucket/file.geoh5", 
            ...                                storage_options={"anon": False})
            >>> # Save reference for later use
            >>> with open("reference.json", "w") as f:
            ...     json.dump(ref, f)
        """
        file_path = str(file_path)
        storage_options = storage_options or {}
        
        # Set default storage options for cloud access
        so = {
            "default_fill_cache": False,
            "default_cache_type": "first",
            **storage_options
        }
        
        # Open file and create reference
        with fsspec.open(file_path, **so) as file_handle:
            h5_translator = SingleHdf5ToZarr(
                file_handle,
                file_path,
                inline_threshold=self.inline_threshold,
                **kwargs
            )
            reference = h5_translator.translate()
        
        return reference
    
    def create_references_batch(
        self,
        file_paths: list,
        storage_options: Optional[Dict[str, Any]] = None,
        **kwargs
    ) -> list:
        """
        Create kerchunk references for multiple geoh5 files.
        
        Args:
            file_paths: List of paths to geoh5 files
            storage_options: Options for fsspec file access
            **kwargs: Additional arguments passed to SingleHdf5ToZarr
            
        Returns:
            List of reference dictionaries
            
        Example:
            >>> reader = Geoh5Reader()
            >>> files = ["file1.geoh5", "file2.geoh5"]
            >>> refs = reader.create_references_batch(files)
        """
        references = []
        for file_path in file_paths:
            try:
                ref = self.create_reference(file_path, storage_options, **kwargs)
                references.append(ref)
            except Exception as e:
                print(f"Error processing {file_path}: {e}")
                references.append(None)
        
        return references
    
    def save_reference(
        self,
        reference: Dict[str, Any],
        output_path: Union[str, Path]
    ) -> None:
        """
        Save a kerchunk reference to a JSON file.
        
        Args:
            reference: The kerchunk reference dictionary
            output_path: Path where to save the JSON file
            
        Example:
            >>> reader = Geoh5Reader()
            >>> ref = reader.create_reference("file.geoh5")
            >>> reader.save_reference(ref, "file_reference.json")
        """
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'w') as f:
            json.dump(reference, f)
    
    def load_reference(self, reference_path: Union[str, Path]) -> Dict[str, Any]:
        """
        Load a kerchunk reference from a JSON file.
        
        Args:
            reference_path: Path to the reference JSON file
            
        Returns:
            The reference dictionary
            
        Example:
            >>> reader = Geoh5Reader()
            >>> ref = reader.load_reference("file_reference.json")
        """
        with open(reference_path, 'r') as f:
            return json.load(f)
