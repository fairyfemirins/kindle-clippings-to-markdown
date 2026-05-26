from setuptools import setup, find_packages

setup(
    name="kindle-clippings",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "click>=8.0.0",
    ],
    entry_points={
        "console_scripts": [
            "kindle-clippings = kindle_clippings.cli:cli",
        ],
    },
)