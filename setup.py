"""
Setup script for kerchunk-geoh5 library.
"""

from setuptools import setup

# Read requirements from requirements.txt
with open('requirements.txt') as f:
    requirements = [line.strip() for line in f if line.strip() and not line.startswith('#')]

setup(
    name='kerchunk-geoh5',
    use_scm_version=False,
    version='0.1.0',
    install_requires=requirements,
)
