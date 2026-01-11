"""
Geoh5Scanner: Scan and analyze geoh5 file structure.
"""

from typing import Dict, List, Any, Optional
import zarr
from kerchunk_geoh5.navigator import DataNavigator


class Geoh5Scanner:
    """
    Scan and analyze the structure of geoh5 files.
    
    This class provides utilities to explore geoh5 file structure,
    identify data types, and extract metadata.
    
    Attributes:
        navigator (DataNavigator): Navigator for the geoh5 file
    """
    
    def __init__(self, navigator: DataNavigator):
        """
        Initialize scanner with a DataNavigator.
        
        Args:
            navigator: DataNavigator instance for the geoh5 file
            
        Example:
            >>> from kerchunk_geoh5 import DataNavigator, Geoh5Scanner
            >>> nav = DataNavigator("reference.json")
            >>> scanner = Geoh5Scanner(nav)
        """
        self.navigator = navigator
    
    def scan_full_structure(self) -> Dict[str, Any]:
        """
        Perform a comprehensive scan of the geoh5 file structure.
        
        Returns:
            Dictionary with complete structure information
            
        Example:
            >>> scanner = Geoh5Scanner(navigator)
            >>> structure = scanner.scan_full_structure()
        """
        structure = {
            'geoscience': self.navigator.get_geoscience_structure(),
            'root_groups': self.navigator.list_groups(),
            'data_summary': self.scan_data_items(),
            'object_summary': self.scan_objects()
        }
        return structure
    
    def scan_data_items(self, path: str = "GEOSCIENCE/Data") -> List[Dict[str, Any]]:
        """
        Scan all data items in the geoh5 file.
        
        Args:
            path: Path to scan (default: GEOSCIENCE/Data)
            
        Returns:
            List of dictionaries with data item information
            
        Example:
            >>> scanner = Geoh5Scanner(navigator)
            >>> data_items = scanner.scan_data_items()
        """
        items = []
        
        try:
            data_group = self.navigator.zarr_group[path]
            
            for key in data_group.keys():
                try:
                    item_group = data_group[key]
                    attrs = dict(item_group.attrs) if hasattr(item_group, 'attrs') else {}
                    
                    # Try to get Data array info
                    data_info = None
                    if 'Data' in item_group:
                        data_array = item_group['Data']
                        data_info = {
                            'shape': data_array.shape,
                            'dtype': str(data_array.dtype),
                            'size': int(data_array.size)
                        }
                    
                    items.append({
                        'uuid': key,
                        'attributes': attrs,
                        'data_info': data_info
                    })
                except Exception as e:
                    items.append({
                        'uuid': key,
                        'error': str(e)
                    })
        except KeyError:
            pass
        
        return items
    
    def scan_objects(self, path: str = "GEOSCIENCE/Groups") -> List[Dict[str, Any]]:
        """
        Scan geoscience objects in the file.
        
        Args:
            path: Path to scan (default: GEOSCIENCE/Groups)
            
        Returns:
            List of dictionaries with object information
            
        Example:
            >>> scanner = Geoh5Scanner(navigator)
            >>> objects = scanner.scan_objects()
        """
        objects = []
        
        try:
            groups = self.navigator.zarr_group[path]
            
            for group_key in groups.keys():
                group = groups[group_key]
                
                if 'Objects' in group:
                    for obj_key in group['Objects'].keys():
                        try:
                            obj = group['Objects'][obj_key]
                            attrs = dict(obj.attrs) if hasattr(obj, 'attrs') else {}
                            
                            # Check for vertices
                            has_vertices = 'Vertices' in obj if hasattr(obj, '__contains__') else False
                            
                            objects.append({
                                'group_uuid': group_key,
                                'object_uuid': obj_key,
                                'attributes': attrs,
                                'has_vertices': has_vertices,
                                'type': attrs.get('Name', 'Unknown')
                            })
                        except Exception as e:
                            objects.append({
                                'group_uuid': group_key,
                                'object_uuid': obj_key,
                                'error': str(e)
                            })
        except KeyError:
            pass
        
        return objects
    
    def find_block_models(self) -> List[Dict[str, Any]]:
        """
        Find block model data in the geoh5 file.
        
        Block models are typically identified by:
        - Size between 10,000 and 20,000 elements
        - Associated with BlockModel object type
        
        Returns:
            List of block model information dictionaries
            
        Example:
            >>> scanner = Geoh5Scanner(navigator)
            >>> models = scanner.find_block_models()
        """
        # Find data by size (typical block model size)
        candidates = self.navigator.find_data_by_shape(10000, 20000)
        
        # Try to match with object metadata
        objects = self.scan_objects()
        block_model_objects = [
            obj for obj in objects 
            if 'BlockModel' in obj.get('type', '')
        ]
        
        return {
            'data_candidates': candidates,
            'block_model_objects': block_model_objects
        }
    
    def get_summary_statistics(self) -> Dict[str, Any]:
        """
        Get summary statistics for the geoh5 file.
        
        Returns:
            Dictionary with counts and summary information
            
        Example:
            >>> scanner = Geoh5Scanner(navigator)
            >>> stats = scanner.get_summary_statistics()
        """
        data_items = self.scan_data_items()
        objects = self.scan_objects()
        
        # Count valid items
        valid_data = [d for d in data_items if 'error' not in d]
        valid_objects = [o for o in objects if 'error' not in o]
        
        # Size statistics
        sizes = [d['data_info']['size'] for d in valid_data if d.get('data_info')]
        
        stats = {
            'total_data_items': len(data_items),
            'valid_data_items': len(valid_data),
            'total_objects': len(objects),
            'valid_objects': len(valid_objects),
            'data_size_stats': {
                'min': min(sizes) if sizes else 0,
                'max': max(sizes) if sizes else 0,
                'count': len(sizes)
            }
        }
        
        return stats
    
    def export_structure_report(self, output_path: Optional[str] = None) -> str:
        """
        Export a human-readable structure report.
        
        Args:
            output_path: Optional path to save report (if None, returns string)
            
        Returns:
            String containing the report
            
        Example:
            >>> scanner = Geoh5Scanner(navigator)
            >>> report = scanner.export_structure_report("structure.txt")
        """
        structure = self.scan_full_structure()
        stats = self.get_summary_statistics()
        
        report_lines = [
            "=" * 60,
            "GEOH5 FILE STRUCTURE REPORT",
            "=" * 60,
            "",
            "Summary Statistics:",
            f"  Total Data Items: {stats['total_data_items']}",
            f"  Valid Data Items: {stats['valid_data_items']}",
            f"  Total Objects: {stats['total_objects']}",
            f"  Valid Objects: {stats['valid_objects']}",
            "",
            "Data Size Statistics:",
            f"  Minimum size: {stats['data_size_stats']['min']}",
            f"  Maximum size: {stats['data_size_stats']['max']}",
            f"  Count: {stats['data_size_stats']['count']}",
            "",
            "Root Groups:",
            *[f"  - {group}" for group in structure['root_groups']],
            "",
            "=" * 60
        ]
        
        report = "\n".join(report_lines)
        
        if output_path:
            with open(output_path, 'w') as f:
                f.write(report)
        
        return report
