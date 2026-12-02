"""
Thin wrapper around setuptools.build_meta that picks up which
public_regulated_data_types ref to compile from the PEP 517 config_settings:

    pip install public-regulated-data-types --no-binary :all: -C ref=<commit|tag|branch>
"""

import os

from setuptools import build_meta as _orig
from setuptools.build_meta import *  # noqa: F401,F403

REF_KEY = "ref"
REF_ENV = "PRDT_REF"


def _apply(config_settings):
    if not config_settings or REF_KEY not in config_settings:
        return config_settings
    config_settings = dict(config_settings)
    os.environ[REF_ENV] = config_settings.pop(REF_KEY)
    return config_settings


def build_wheel(wheel_directory, config_settings=None, metadata_directory=None):
    return _orig.build_wheel(wheel_directory, _apply(config_settings), metadata_directory)


def build_sdist(sdist_directory, config_settings=None):
    return _orig.build_sdist(sdist_directory, _apply(config_settings))


def build_editable(wheel_directory, config_settings=None, metadata_directory=None):
    return _orig.build_editable(wheel_directory, _apply(config_settings), metadata_directory)
