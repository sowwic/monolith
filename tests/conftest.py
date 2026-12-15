import os
import pathlib
import shutil
import pytest
from collections.abc import Generator
from monolith.api.v1 import Project

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

TEST_PROJECT_NICE_NAME = "Test Project"
TEST_PROJECT_NAME = "test_project"


@pytest.fixture(scope="session")
def output_dir() -> pathlib.Path:
    """Output directory for tests.

    Returns:
        pathlib.Path: path to test output directory.

    """
    out_dir = pathlib.Path.cwd() / ".test_output"
    out_dir.mkdir(exist_ok=True)
    return out_dir


@pytest.fixture(scope="module")
def project(output_dir: pathlib.Path) -> Generator:
    project_instance = Project.create(
        name=TEST_PROJECT_NAME, parent_path=output_dir, override=True
    )
    yield project_instance
    shutil.rmtree(project_instance.path, ignore_errors=True)
