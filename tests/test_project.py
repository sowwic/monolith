from monolith.api.v1 import Project


def test_project_template_src():
    assert Project.template_src(), "Project template source is empty"


def test_project_creation(project: Project):
    assert project.path.is_dir(), f"Project path does not exist: {project.path}"


def test_project_has_metadata(project: Project):
    assert project.metadata_file_path.is_file(), "Project metadata file does not exist"
    assert isinstance(project.metadata, dict), "Project metadata is not a dictionary"


def test_project_metadata_tags_default_value(project: Project):
    assert project.metadata.get("tags") == {}, (
        "Project tags metadata default value is incorrect"
    )


def test_project_has_assets_dir(project: Project):
    assert project.assets_dir.is_dir(), "Project assets directory does not exist"


def test_project_has_shots_dir(project: Project):
    assert project.shots_dir.is_dir(), "Project shots directory does not exist"


def test_project_is_git_repo_with_answers(project: Project):
    assert (project.path / ".git").is_dir()
    assert (project.path / ".copier-answers.yml").is_file()


def test_project_update(project: Project):
    project.update()
