import logging
import json
import os
import pathlib
import subprocess
import copier

LOGGER = logging.getLogger(__name__)


class Project:
    # Copier template repo. Override with the MONOLITH_PROJECT_TEMPLATE env variable
    # (e.g. a local clone path) when developing the template.
    DEFAULT_TEMPLATE_SRC = "gh:sowwic/copier-monolith-project"
    TEMPLATE_ENV_VAR = "MONOLITH_PROJECT_TEMPLATE"

    ASSETS_DIR_NAME = "Assets"
    SHOTS_DIR_NAME = "Shots"
    METADATA_FILE_NAME = "metadata.json"

    def __init__(self, path: pathlib.Path):
        self._path: pathlib.Path = pathlib.Path(path).resolve()

    @classmethod
    def create(cls, name: str, parent_path: pathlib.Path, override=False) -> Project:
        project = cls(path=parent_path / name)
        copier.run_copy(
            src_path=cls.template_src(),
            dst_path=project.path,
            data=project.template_data,
            defaults=True,
            overwrite=override,
            unsafe=True,
            quiet=True,
        )
        # copier update needs a git repo with a clean tree
        project.git("init", "-q")
        project.git("add", "-A")
        project.git("commit", "-q", "-m", "Create project from template")
        return project

    @classmethod
    def template_src(cls) -> str:
        return os.environ.get(cls.TEMPLATE_ENV_VAR) or cls.DEFAULT_TEMPLATE_SRC

    def git(self, *args: str) -> None:
        subprocess.run(["git", "-C", str(self.path), *args], check=True)

    def update(self) -> None:
        """Bring an existing project up to date with the current template."""
        copier.run_update(
            dst_path=self.path,
            defaults=True,
            overwrite=True,
            unsafe=True,
            quiet=True,
            skip_answered=True,
        )

    @property
    def name(self) -> str:
        return self.path.name

    @property
    def path(self) -> pathlib.Path:
        return self._path

    @property
    def template_data(self) -> dict:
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
        return self.path / self.SHOTS_DIR_NAME
