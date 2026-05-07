from setuptools import setup, find_packages

setup(
    name="ember_bench",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "gymnasium[mujoco]",
        "mujoco>=3.0.0",
        "numpy",
        "matplotlib",
    ],
)