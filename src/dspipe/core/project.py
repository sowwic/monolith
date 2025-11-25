class Project:

    def __init__(self):
        self._name: str = ""

    @classmethod
    def create(cls, name: str) -> "Project":
        project = cls()
        project._name = name
        return project

    @property
    def name(self) -> str:
        return self._name

    def initialize_directory(self) -> None:
        # Logic to initialize project directory
        pass
