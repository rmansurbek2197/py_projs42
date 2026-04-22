import setuptools

setuptools.setup(
    name='my_package',
    version='1.0',
    author='John Doe',
    author_email='johndoe@example.com',
    description='A package for testing',
    packages=setuptools.find_packages(),
    install_requires=['requests', 'numpy'],
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.6',
)

from setuptools import setup, find_packages

setup(
    name='my_package',
    packages=find_packages(),
    version='1.0',
    license='MIT',
    description='A package for testing',
    author='John Doe',
    author_email='johndoe@example.com',
    url='https://github.com/johndoe/my_package',
    keywords=['testing', 'package'],
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Intended Audience :: Developers',
        'Topic :: Software Development :: Testing',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.6',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
    ],
)

import os

def read(file_name):
    return open(os.path.join(os.path.dirname(__file__), file_name)).read()

setup(
    name='my_package',
    version='1.0',
    author='John Doe',
    author_email='johndoe@example.com',
    packages=['my_package', 'my_package/subpackage'],
    install_requires=['requests', 'numpy'],
    long_description=read('README.md'),
    long_description_content_type='text/markdown',
    url='https://github.com/johndoe/my_package',
    license='MIT',
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Intended Audience :: Developers',
        'Topic :: Software Development :: Testing',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.6',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
    ],
)

from setuptools import setup
from my_package import __version__

setup(
    name='my_package',
    version=__version__,
    author='John Doe',
    author_email='johndoe@example.com',
    packages=['my_package', 'my_package/subpackage'],
    install_requires=['requests', 'numpy'],
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Intended Audience :: Developers',
        'Topic :: Software Development :: Testing',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.6',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
    ],
)

import os
import sys
from setuptools import setup, find_packages

if sys.version_info < (3, 6):
    print('Python 3.6 or higher is required')
    sys.exit(1)

setup(
    name='my_package',
    packages=find_packages(),
    version='1.0',
    license='MIT',
    description='A package for testing',
    author='John Doe',
    author_email='johndoe@example.com',
    url='https://github.com/johndoe/my_package',
    keywords=['testing', 'package'],
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Intended Audience :: Developers',
        'Topic :: Software Development :: Testing',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.6',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
    ],
)