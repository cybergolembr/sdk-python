from setuptools import setup, find_packages

setup(
    name="cybergolem-sdk",
    version="1.0.0",
    author="BrunoBuzzeto - CyberGolem Team",
    description="CyberGolem Monitoring Python SDK",
    packages=find_packages(),
    install_requires=[
        "requests>=2.25.0",
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: ISC License (ISCL)",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.6',
)
