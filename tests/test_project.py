from dspipe.api.v1 import Project


def test_project_creation():
    project = Project.create(name="Test Project")
    assert project.name == "Test Project"
