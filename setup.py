from setuptools import setup, find_packages

setup(
    name='tzf_explorer',
    version='0.1.0',
    packages=find_packages(),
    install_requires=[
        'timezonefinder',
    ],
    description='Get timezone name from lat/lng using timezonefinder',
    author='Your Name',
    license='MIT',
)
