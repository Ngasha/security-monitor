from setuptools import setup, find_packages

setup(
    name="security-monitor",
    version="1.8.0",
    packages=find_packages(),
    install_requires=[
        "click>=8.1.7",
        "paramiko>=3.4.0",
        "psutil>=5.9.8",
    ],
    entry_points={
        "console_scripts": [
            "secmon=secmon.cli:main",
        ],
    },
    author="Peter Nganga Waweru",
    description="Enterprise security monitoring and automation system",
)
