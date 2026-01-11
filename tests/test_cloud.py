"""
Test CloudAccessor functionality.
"""


def test_storage_options():
    """Test storage options generation."""
    from kerchunk_geoh5 import CloudAccessor
    
    # Anonymous access
    cloud = CloudAccessor()
    opts = cloud.get_storage_options()
    assert opts["anon"] == True
    
    # With credentials
    creds = {
        'AWS_ACCESS_KEY_ID': 'test_key',
        'AWS_SECRET_ACCESS_KEY': 'test_secret'
    }
    cloud2 = CloudAccessor(credentials=creds)
    opts2 = cloud2.get_storage_options()
    assert opts2["anon"] == False
    assert "default_fill_cache" in opts2


def test_remote_options():
    """Test remote options generation."""
    from kerchunk_geoh5 import CloudAccessor
    
    # Anonymous access
    cloud = CloudAccessor()
    opts = cloud.get_remote_options()
    assert opts == {}
    
    # With credentials
    creds = {
        'AWS_ACCESS_KEY_ID': 'test_key',
        'AWS_SECRET_ACCESS_KEY': 'test_secret'
    }
    cloud2 = CloudAccessor(credentials=creds, region="us-east-1")
    opts2 = cloud2.get_remote_options()
    assert opts2["key"] == "test_key"
    assert opts2["secret"] == "test_secret"
    assert opts2["client_kwargs"]["region_name"] == "us-east-1"


if __name__ == "__main__":
    test_storage_options()
    test_remote_options()
    print("All cloud tests passed!")
