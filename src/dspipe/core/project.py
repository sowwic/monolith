import logging
import json
import pathlib
from cookiecutter.main import cookiecutter
from ..templates import cookiecutter_templates

LOGGER = logging.getLogger(__name__)


class Project:
    TEMPLATE_PATH = pathlib.Path(cookiecutter_templates.__file__).parent / "project"

    ASSETS_DIR_NAME = "Assets"
    SHOTS_DIR_NAME = "Assets"
    METADATA_FILE_NAME = "metadata.json"

    def __init__(self, path: pathlib.Path):
        self._path: pathlib.Path = path

    @classmethod
    def create(cls, name: str, parent_path: pathlib.Path, override=False) -> "Project":
        project = cls(path=parent_path / name)
        cookiecutter(
            template=cls.TEMPLATE_PATH.as_posix(),
            no_input=True,
            extra_context=project.cookiecutter_context_data,
            output_dir=project.path.parent,
            overwrite_if_exists=override,
        )
        return project

    @property
    def name(self) -> str:
        return self.path.name

    @property
    def path(self) -> pathlib.Path:
        return self._path

    @property
    def cookiecutter_context_data(self) -> dict:
        return {"project_name": self.name}

    @property
    def metadata_file_path(self) -> pathlib.Path:
        return self.path / self.METADATA_FILE_NAME

    @property
    def metadata(self) -> dict:
        return json.loads(self.metadata_file_path.read_text())

    @property
    def assets_dir(self) -> pathlib.Path:
        return self.path / self.ASSETS_DIR_NAME

    @property
    def shots_dir(self) -> pathlib.Path:
        return self.path / self.ASSETS_DIR_NAME
