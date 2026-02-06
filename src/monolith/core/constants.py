import os
import platformdirs
import pathlib

APPLICATION_TITLE = "monolith"
ORGANIZATION_NAME = "sowwic"

DEBUG = int(os.getenv("HAZBIN_DEBUG", 0))

APP_DATA_DIR = pathlib.Path(
    platformdirs.user_data_dir(
        appname=APPLICATION_TITLE,
        appauthor=ORGANIZATION_NAME,
        roaming=False,
        ensure_exists=True,
    )
)
