import os
from setuptools import setup, find_packages

# Base version
BASE_VERSION = "0.0"

# Micro version is set by the CI pipeline (epoch time), defaults to 0 if not set.
# micro_version = os.environ.get("CI_PIPELINE_ID", "0")
# version = f"{BASE_VERSION}.{micro_version}"

setup(
    name="hello-world",
    version="0.0.0",
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    description="A simple hello world package for the attestation POC",
    author="Cisco Security Services",
    python_requires=">=3.7",
    entry_points={
        'console_scripts': [
            'hello-world=hello_world.main:main',
        ],
    },
)
