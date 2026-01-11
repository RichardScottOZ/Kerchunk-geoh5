"""
kerchunk_geoh5: A robust and generalizable library for reading geoh5 files with kerchunk.

This library provides tools to create kerchunk references for geoh5/Geoscience Analyst files,
enabling efficient cloud-based access to geoscience data stored in HDF5 format.
"""

__version__ = "0.1.0"

from kerchunk_geoh5.reader import Geoh5Reader
from kerchunk_geoh5.scanner import Geoh5Scanner
from kerchunk_geoh5.cloud import CloudAccessor
from kerchunk_geoh5.navigator import DataNavigator

__all__ = [
    "Geoh5Reader",
    "Geoh5Scanner", 
    "CloudAccessor",
    "DataNavigator",
]
