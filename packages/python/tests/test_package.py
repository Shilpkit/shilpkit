from importlib.metadata import metadata
from importlib.resources import files

import shilpkit


def test_version_matches_package_metadata() -> None:
    assert shilpkit.__version__ == metadata("shilpkit")["Version"]


def test_package_ships_type_information() -> None:
    assert files("shilpkit").joinpath("py.typed").is_file()
