"""
CloudAccessor: Handle cloud storage access for geoh5 files.
"""

import configparser
import contextlib
import os
from typing import Dict, Optional
from pathlib import Path

import s3fs


class CloudAccessor:
    """
    Handle cloud storage access with credential management.
    
    This class provides utilities for accessing geoh5 files stored in
    cloud storage (primarily S3) with proper credential handling.
    
    Attributes:
        credentials (dict): Stored cloud credentials
        s3 (s3fs.S3FileSystem): S3 filesystem instance
    """
    
    def __init__(
        self,
        profile: Optional[str] = None,
        credentials: Optional[Dict[str, str]] = None,
        region: str = "us-west-2"
    ):
        """
        Initialize CloudAccessor with credentials.
        
        Args:
            profile: AWS profile name from ~/.aws/credentials
            credentials: Direct credential dictionary with keys:
                        'aws_access_key_id', 'aws_secret_access_key', 'region'
            region: AWS region to use (default: us-west-2)
        """
        self.profile = profile
        self.region = region
        self.credentials = credentials or {}
        self._s3 = None
        
        # Load credentials from profile if specified
        if profile and not credentials:
            self.credentials = self.load_aws_credentials(profile)
    
    @staticmethod
    def load_aws_credentials(profile: str = "default") -> Dict[str, str]:
        """
        Load AWS credentials from ~/.aws/credentials file.
        
        Args:
            profile: AWS profile name to load
            
        Returns:
            Dictionary with uppercase credential keys
            
        Example:
            >>> accessor = CloudAccessor()
            >>> creds = accessor.load_aws_credentials("myprofile")
        """
        parser = configparser.RawConfigParser()
        creds_path = Path.home() / ".aws" / "credentials"
        parser.read(creds_path)
        
        try:
            credentials = dict(parser.items(profile))
            all_credentials = {key.upper(): value for key, value in credentials.items()}
            
            # Normalize region key
            with contextlib.suppress(KeyError):
                all_credentials["AWS_REGION"] = all_credentials.pop("REGION")
            
            return all_credentials
        except Exception as e:
            raise ValueError(f"Failed to load credentials for profile '{profile}': {e}")
    
    @property
    def s3(self) -> s3fs.S3FileSystem:
        """
        Get or create S3FileSystem instance.
        
        Returns:
            Configured S3FileSystem instance
        """
        if self._s3 is None:
            if self.profile:
                self._s3 = s3fs.S3FileSystem(profile=self.profile)
            elif self.credentials:
                self._s3 = s3fs.S3FileSystem(
                    key=self.credentials.get('AWS_ACCESS_KEY_ID'),
                    secret=self.credentials.get('AWS_SECRET_ACCESS_KEY'),
                    client_kwargs={"region_name": self.region}
                )
            else:
                # Anonymous access
                self._s3 = s3fs.S3FileSystem(anon=True)
        
        return self._s3
    
    def get_storage_options(self) -> Dict[str, Any]:
        """
        Get fsspec storage options for file access.
        
        Returns:
            Dictionary of storage options for fsspec
            
        Example:
            >>> accessor = CloudAccessor(profile="myprofile")
            >>> opts = accessor.get_storage_options()
            >>> # Use with fsspec
            >>> import fsspec
            >>> fs = fsspec.filesystem("s3", **opts)
        """
        if not self.credentials:
            return {"anon": True}
        
        return {
            "anon": False,
            "default_fill_cache": False,
            "default_cache_type": "first"
        }
    
    def get_remote_options(self) -> Dict[str, Any]:
        """
        Get remote options for kerchunk reference mapper.
        
        Returns:
            Dictionary of remote options for fsspec mapper
            
        Example:
            >>> accessor = CloudAccessor(profile="myprofile")
            >>> opts = accessor.get_remote_options()
            >>> import fsspec
            >>> m = fsspec.get_mapper("reference://", fo="ref.json",
            ...                       remote_protocol="s3", remote_options=opts)
        """
        if not self.credentials:
            return {}
        
        return {
            "key": self.credentials.get('AWS_ACCESS_KEY_ID'),
            "secret": self.credentials.get('AWS_SECRET_ACCESS_KEY'),
            "client_kwargs": {"region_name": self.region}
        }
    
    def list_files(self, bucket: str, prefix: str = "", pattern: str = "*.geoh5") -> list:
        """
        List geoh5 files in an S3 bucket.
        
        Args:
            bucket: S3 bucket name
            prefix: Path prefix within bucket
            pattern: File pattern to match (default: *.geoh5)
            
        Returns:
            List of S3 URLs for matching files
            
        Example:
            >>> accessor = CloudAccessor(profile="myprofile")
            >>> files = accessor.list_files("my-bucket", "data/", "*.geoh5")
        """
        path = f"{bucket}/{prefix}" if prefix else bucket
        files = self.s3.glob(f"{path}/{pattern}")
        return [f"s3://{f}" for f in files]
