"""
Test basic imports and module structure.
"""

def test_imports():
    """Test that all modules can be imported."""
    # Import main package
    import kerchunk_geoh5
    
    # Check version
    assert hasattr(kerchunk_geoh5, '__version__')
    assert kerchunk_geoh5.__version__ == "0.1.0"
    
    # Check exports
    assert hasattr(kerchunk_geoh5, 'Geoh5Reader')
    assert hasattr(kerchunk_geoh5, 'CloudAccessor')
    assert hasattr(kerchunk_geoh5, 'DataNavigator')
    assert hasattr(kerchunk_geoh5, 'Geoh5Scanner')
    
    # Verify __all__
    expected = ['Geoh5Reader', 'Geoh5Scanner', 'CloudAccessor', 'DataNavigator']
    assert kerchunk_geoh5.__all__ == expected


def test_reader_initialization():
    """Test Geoh5Reader can be initialized."""
    from kerchunk_geoh5 import Geoh5Reader
    
    reader = Geoh5Reader()
    assert reader.inline_threshold == 100
    
    reader2 = Geoh5Reader(inline_threshold=200)
    assert reader2.inline_threshold == 200


def test_cloud_accessor_initialization():
    """Test CloudAccessor can be initialized."""
    from kerchunk_geoh5 import CloudAccessor
    
    # Anonymous access
    cloud = CloudAccessor()
    assert cloud.credentials == {}
    
    # With profile
    cloud2 = CloudAccessor(profile="test")
    assert cloud2.profile == "test"
    
    # With credentials
    creds = {'AWS_ACCESS_KEY_ID': 'test', 'AWS_SECRET_ACCESS_KEY': 'test'}
    cloud3 = CloudAccessor(credentials=creds)
    assert cloud3.credentials == creds


if __name__ == "__main__":
    test_imports()
    test_reader_initialization()
    test_cloud_accessor_initialization()
    print("All basic tests passed!")
