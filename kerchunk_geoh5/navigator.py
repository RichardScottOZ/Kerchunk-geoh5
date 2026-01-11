"""
DataNavigator: Navigate and access data in zarr-backed geoh5 files.
"""

from typing import Optional, Dict, Any, List
import numpy as np
import zarr
import fsspec


class DataNavigator:
    """
    Navigate and access data in zarr-backed geoh5 reference files.
    
    This class provides convenient methods to explore and extract data
    from geoh5 files opened through kerchunk references.
    
    Attributes:
        zarr_group (zarr.Group): The root zarr group
        reference_path (str): Path to the reference file
    """
    
    def __init__(
        self,
        reference_path: str,
        remote_protocol: str = "s3",
        remote_options: Optional[Dict[str, Any]] = None
    ):
        """
        Initialize DataNavigator with a kerchunk reference file.
        
        Args:
            reference_path: Path to the kerchunk reference JSON file
            remote_protocol: Protocol for remote storage (default: "s3")
            remote_options: Options for remote storage access
            
        Example:
            >>> navigator = DataNavigator("reference.json",
            ...                          remote_options={"key": "...", "secret": "..."})
        """
        self.reference_path = reference_path
        self.remote_protocol = remote_protocol
        self.remote_options = remote_options or {}
        
        # Create fsspec mapper and open zarr
        mapper = fsspec.get_mapper(
            "reference://",
            fo=reference_path,
            remote_protocol=remote_protocol,
            remote_options=self.remote_options
        )
        self.zarr_group = zarr.open(mapper, mode='r')
    
    def list_groups(self, path: str = "") -> List[str]:
        """
        List groups at a given path in the zarr hierarchy.
        
        Args:
            path: Path within zarr structure (default: root)
            
        Returns:
            List of group names
            
        Example:
            >>> nav = DataNavigator("ref.json")
            >>> groups = nav.list_groups()
            >>> print(groups)  # ['GEOSCIENCE', ...]
        """
        if path:
            group = self.zarr_group[path]
        else:
            group = self.zarr_group
        
        return list(group.group_keys())
    
    def list_arrays(self, path: str = "") -> List[str]:
        """
        List arrays at a given path in the zarr hierarchy.
        
        Args:
            path: Path within zarr structure
            
        Returns:
            List of array names
            
        Example:
            >>> nav = DataNavigator("ref.json")
            >>> arrays = nav.list_arrays("GEOSCIENCE/Data")
        """
        if path:
            group = self.zarr_group[path]
        else:
            group = self.zarr_group
        
        return list(group.array_keys())
    
    def get_data(self, path: str) -> np.ndarray:
        """
        Get data array at specified path.
        
        Args:
            path: Full path to the data array
            
        Returns:
            NumPy array with the data
            
        Example:
            >>> nav = DataNavigator("ref.json")
            >>> data = nav.get_data("GEOSCIENCE/Data/{uuid}/Data")
        """
        return self.zarr_group[path][:]
    
    def get_attributes(self, path: str) -> Dict[str, Any]:
        """
        Get attributes/metadata for a zarr node.
        
        Args:
            path: Path to the zarr node
            
        Returns:
            Dictionary of attributes
            
        Example:
            >>> nav = DataNavigator("ref.json")
            >>> attrs = nav.get_attributes("GEOSCIENCE")
        """
        node = self.zarr_group[path]
        return dict(node.attrs)
    
    def get_info(self, path: str) -> str:
        """
        Get information about a zarr node.
        
        Args:
            path: Path to the zarr node
            
        Returns:
            String with node information
            
        Example:
            >>> nav = DataNavigator("ref.json")
            >>> info = nav.get_info("GEOSCIENCE/Data")
            >>> print(info)
        """
        return str(self.zarr_group[path].info)
    
    def find_data_by_shape(
        self,
        min_size: Optional[int] = None,
        max_size: Optional[int] = None,
        search_path: str = "GEOSCIENCE/Data"
    ) -> List[Dict[str, Any]]:
        """
        Find data arrays matching size criteria.
        
        Args:
            min_size: Minimum array size (number of elements)
            max_size: Maximum array size (number of elements)
            search_path: Path to search within (default: GEOSCIENCE/Data)
            
        Returns:
            List of dictionaries with 'path', 'shape', and 'size' keys
            
        Example:
            >>> nav = DataNavigator("ref.json")
            >>> # Find block model data (typically 10000-20000 elements)
            >>> results = nav.find_data_by_shape(10000, 20000)
        """
        results = []
        
        try:
            search_group = self.zarr_group[search_path]
        except KeyError:
            return results
        
        # Walk through the hierarchy
        for key in search_group:
            try:
                item = search_group[key]
                if hasattr(item, 'shape'):
                    size = np.prod(item.shape)
                    
                    # Check size criteria
                    if min_size is not None and size < min_size:
                        continue
                    if max_size is not None and size > max_size:
                        continue
                    
                    results.append({
                        'path': f"{search_path}/{key}/Data" if 'Data' in item else f"{search_path}/{key}",
                        'shape': item.shape,
                        'size': size
                    })
                elif hasattr(item, '__iter__'):
                    # Recurse into groups
                    sub_results = self.find_data_by_shape(
                        min_size, max_size, f"{search_path}/{key}"
                    )
                    results.extend(sub_results)
            except Exception:
                continue
        
        return results
    
    def get_geoscience_structure(self) -> Dict[str, Any]:
        """
        Get the structure of the GEOSCIENCE group.
        
        Returns:
            Dictionary describing the geoscience data structure
            
        Example:
            >>> nav = DataNavigator("ref.json")
            >>> structure = nav.get_geoscience_structure()
        """
        structure = {
            'groups': [],
            'data_items': [],
            'objects': []
        }
        
        try:
            geo = self.zarr_group['GEOSCIENCE']
            
            # List main groups
            if 'Groups' in geo:
                structure['groups'] = list(geo['Groups'].keys())
            
            # List data items
            if 'Data' in geo:
                structure['data_items'] = list(geo['Data'].keys())
            
            # List objects
            if 'Objects' in geo:
                structure['objects'] = list(geo['Objects'].keys())
                
        except KeyError:
            pass
        
        return structure
    
    def extract_vertices(self, object_path: str) -> Optional[np.ndarray]:
        """
        Extract vertex coordinates from a geoscience object.
        
        Args:
            object_path: Path to the object in GEOSCIENCE/Groups/.../Objects/
            
        Returns:
            NumPy array of vertices or None if not found
            
        Example:
            >>> nav = DataNavigator("ref.json")
            >>> vertices = nav.extract_vertices("GEOSCIENCE/Groups/{uuid}/Objects/{uuid}")
        """
        try:
            vertices_path = f"{object_path}/Vertices"
            vertices = self.zarr_group[vertices_path]
            return vertices[:]
        except KeyError:
            return None
