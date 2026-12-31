#!/usr/bin/env python
import os
import re

from pathlib import Path

from setuptools import setup


def local_open(fname):
    return open(os.path.join(os.path.dirname(__file__), fname))


def read_md(f):
    return open(f, encoding="utf-8").read()


def get_version(package):
    """
    Return package version as listed in `__version__` in `init.py`.
    """
    package_path = Path(package, "__init__.py")
    version_match = re.compile(r"^__version__ = ['\"]([^'\"]*)['\"]")
    with open(package_path) as init_py:
        return version_match.search(init_py.read()).group(1)


def get_packages(package):
    """
    Return root package and all sub-packages.
    """
    return [
        dirpath
        for dirpath, _, _ in os.walk(package)
        if os.path.exists(os.path.join(dirpath, "__init__.py"))
    ]


def get_package_data(package):
    """
    Return all files under the root package, that are not in a
    package themselves.
    """
    walk = [
        (dirpath.replace(package + os.sep, "", 1), filenames)
        for dirpath, _, filenames in os.walk(package)
        if not os.path.exists(os.path.join(dirpath, "__init__.py"))
    ]

    filepaths = [
        os.path.join(root, filename)
        for root, filenames in walk
        for filename in filenames
    ]
    return {package: filepaths}


version = get_version("drf_tweaks")


requirements = local_open("requirements/requirements-base.txt")
required_to_install = [dist.strip() for dist in requirements.readlines()]

setup(
    name="drf_tweaks",
    version=version,
    url="https://github.com/HealthByRo/drf_tweaks",
    license="MIT",
    description="Set of tweaks for Django Rest Framework",
    long_description=read_md("README.rst"),
    author="Pawel Krzyzaniak",
    author_email="pawelk@ro.co",
    packages=get_packages("drf_tweaks"),
    package_data=get_package_data("drf_tweaks"),
    install_requires=required_to_install,
    zip_safe=False,
    classifiers=[
        "Development Status :: 4 - Beta",
        "Environment :: Web Environment",
        "Framework :: Django",
        "Intended Audience :: Developers",
        "Operating System :: OS Independent",
        "Programming Language :: Python",
        "Programming Language :: Python :: 3.8",
        "Topic :: Internet :: WWW/HTTP",
    ],
)
