# Tutorial
# https://github.com/areed1192/sigma-coding for help with setup
# https://www.youtube.com/watch?v=avtVgeO7DV8&list=PLcFcktZ0wnNm_P4SDR4aDVGqt4MeuSMfS&index=3 
# Install in editable mode, so any changes in this folder will be made immediately instead of using uninstall and install everytime changes are made 
# pip3 install -e .


from setuptools import setup
from setuptools import find_namespace_packages

setup(
    # Define library name, this is what is used along with pip install
    name='TNEWTAPI',

    # Define the author of the repository
    author='Yimeng Chan',

    # Define the author's email
    author_email='yi.chan@psi.ch',

    # Link to url
    # url=

    # Define the version of this library
    # Read as:
    # Major version: 0
    # Minor version: 0
    # Maintanence version: 0
    # .dev1: development release
    # a1: alpha release
    # b1: beta release

    version='0.0.0a1',

    description='A python based wrapper to setup depletion for mgxs-openmc for proof of concept testing of the lumped fission product model. No edit of the openmc code needed.',

   # not strictly for this python version
    python_requires='>=3.13.9', 

    # packages I want to "build"
    packages=['mgxsopenmcdeplete'],
    
    # These are the dependencies in this library
    #install_requires=[
    #   "numpy==1.19.0",
    #   pyevtk==1.5.0
    # ]

    install_requires=[
        "openmc>=0.15.2",
    ],







)

