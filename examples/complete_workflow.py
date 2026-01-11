"""
Complete workflow example: From geoh5 file to data analysis.

This example demonstrates a complete workflow:
1. Create kerchunk reference from S3 file
2. Navigate and explore the structure
3. Extract and analyze block model data
4. Generate summary report
"""

from kerchunk_geoh5 import Geoh5Reader, DataNavigator, Geoh5Scanner, CloudAccessor
import numpy as np

def main():
    # Configuration
    s3_file = "s3://my-bucket/data/sample.geoh5"
    reference_path = "sample_reference.json"
    
    # Step 1: Set up cloud access
    print("Setting up cloud access...")
    cloud = CloudAccessor(profile="myprofile")
    storage_options = cloud.get_storage_options()
    remote_options = cloud.get_remote_options()
    
    # Step 2: Create kerchunk reference
    print(f"Creating reference for {s3_file}...")
    reader = Geoh5Reader(inline_threshold=100)
    reference = reader.create_reference(s3_file, storage_options=storage_options)
    reader.save_reference(reference, reference_path)
    print(f"Reference saved to {reference_path}")
    
    # Step 3: Navigate the data
    print("\nNavigating data structure...")
    navigator = DataNavigator(reference_path, remote_protocol="s3", remote_options=remote_options)
    
    # Step 4: Scan structure
    print("Scanning structure...")
    scanner = Geoh5Scanner(navigator)
    stats = scanner.get_summary_statistics()
    
    print(f"\nFile contains:")
    print(f"  - {stats['valid_data_items']} data items")
    print(f"  - {stats['valid_objects']} objects")
    
    # Step 5: Find and analyze block models
    print("\nSearching for block models...")
    block_models = navigator.find_data_by_shape(min_size=10000, max_size=20000)
    
    if block_models:
        print(f"Found {len(block_models)} block model candidates")
        
        # Extract first block model
        first_model = block_models[0]
        print(f"\nAnalyzing: {first_model['path']}")
        data = navigator.get_data(first_model['path'])
        
        # Compute statistics
        print(f"  Shape: {data.shape}")
        print(f"  Data type: {data.dtype}")
        print(f"  Min: {data.min():.4f}")
        print(f"  Max: {data.max():.4f}")
        print(f"  Mean: {data.mean():.4f}")
        print(f"  Std: {data.std():.4f}")
        
        # Compute histogram
        hist, bins = np.histogram(data, bins=20)
        print(f"\nHistogram:")
        for i in range(len(hist)):
            bar = "=" * int(hist[i] / hist.max() * 40)
            print(f"  [{bins[i]:7.3f} - {bins[i+1]:7.3f}]: {bar} ({hist[i]})")
    else:
        print("No block models found")
    
    # Step 6: Export structure report
    print("\nGenerating structure report...")
    report_path = "structure_report.txt"
    scanner.export_structure_report(report_path)
    print(f"Report saved to {report_path}")
    
    print("\nWorkflow complete!")

if __name__ == "__main__":
    main()
