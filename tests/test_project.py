from dspipe.api.v1 import Project
import pathlib


TEST_PROJECT_NICE_NAME = "Test Project Creation"
TEST_PROJECT_NAME = "test_project_creation"


def test_project_template_path():
    assert Project.TEMPLATE_PATH.is_dir(), "Project template path does not exist"


def test_project_creation(output_dir: pathlib.Path):
    project = Project.create(name=TEST_PROJECT_NICE_NAME, parent_path=output_dir)
    assert project.path == output_dir / project.name, "Project path is incorrect"


def test_project_has_metadata(output_dir: pathlib.Path):
    project = Project(output_dir / TEST_PROJECT_NAME)
    assert project.metadata_file_path.is_file(), "Project metadata file does not exist"
    assert isinstance(project.metadata, dict), "Project metadata is not a dictionary"


def test_project_metadata_nice_name_is_correct(output_dir: pathlib.Path):
    project = Project(output_dir / TEST_PROJECT_NAME)
    assert project.metadata.get("nice_name") == TEST_PROJECT_NICE_NAME, (
        "Project nice_name metadata is incorrect"
    )


def test_project_metadata_tags_default_value(output_dir: pathlib.Path):
    project = Project(output_dir / TEST_PROJECT_NAME)
    assert project.metadata.get("tags") == {}, (
        "Project tags metadata default value is incorrect"
    )


def test_project_has_assets_dir(output_dir: pathlib.Path):
    project = Project(output_dir / TEST_PROJECT_NAME)
    assert project.assets_dir.is_dir(), "Project assets directory does not exist"


def test_project_has_shots_dir(output_dir: pathlib.Path):
    project = Project(output_dir / TEST_PROJECT_NAME)
    assert project.shots_dir.is_dir(), "Project shots directory does not exist"
