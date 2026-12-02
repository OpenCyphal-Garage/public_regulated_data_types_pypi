import io
import os
import tarfile
import tempfile
import urllib.request
from pathlib import Path

from setuptools import setup
from setuptools.command.build_py import build_py
from setuptools.dist import Distribution

REPO = "OpenCyphal/public_regulated_data_types"
ROOT_NAMESPACES = ["uavcan", "reg"]


def fetch_dsdl(ref: str, dest: Path) -> Path:
    url = f"https://github.com/{REPO}/archive/{ref}.tar.gz"
    with urllib.request.urlopen(url) as resp:
        data = resp.read()
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tar:
        tar.extractall(dest, filter="data")
    (src,) = dest.iterdir()
    return src


class BuildPy(build_py):
    def run(self) -> None:
        import pycyphal.dsdl

        super().run()
        ref = os.environ.get("PRDT_REF", "master")
        with tempfile.TemporaryDirectory() as tmp:
            src = fetch_dsdl(ref, Path(tmp))
            pycyphal.dsdl.compile_all(
                [src / ns for ns in ROOT_NAMESPACES],
                output_directory=Path(self.build_lib),
            )


class GeneratedDistribution(Distribution):
    # There are no python sources in this repo, everything is generated in build_py.
    # Without this setuptools skips build_py and install_lib and we end up with an empty wheel.
    def has_pure_modules(self) -> bool:
        return True


setup(distclass=GeneratedDistribution, cmdclass={"build_py": BuildPy})
