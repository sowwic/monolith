from dspipe.api.v1 import Project
import pathlib


TEST_PROJECT_NICE_NAME = "Test Project"
TEST_PROJECT_NAME = "test_project"


def test_project_template_path():
    assert Project.TEMPLATE_PATH.is_dir()


def test_project_creation(output_dir: pathlib.Path):
    project = Project.create(name=TEST_PROJECT_NICE_NAME, parent_path=output_dir)
    assert project.path == output_dir / project.name


def test_project_has_metadata(output_dir: pathlib.Path):
    project = Project(output_dir / TEST_PROJECT_NAME)
    assert project.metadata_file_path.is_file()


def test_project_metadata_nice_name_is_correct(output_dir: pathlib.Path):
    project = Project(output_dir / TEST_PROJECT_NAME)
    assert project.metadata.get("nice_name") == TEST_PROJECT_NICE_NAME


def test_project_has_assets_dir(output_dir: pathlib.Path):
    project = Project(output_dir / TEST_PROJECT_NAME)
    assert project.assets_dir.is_dir()


def test_project_has_shots_dir(output_dir: pathlib.Path):
    project = Project(output_dir / TEST_PROJECT_NAME)
    assert project.shots_dir.is_dir()
