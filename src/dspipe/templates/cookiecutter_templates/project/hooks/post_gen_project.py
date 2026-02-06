"""Post-generation hook to clean up temporary files."""

import pathlib

# Remove .gitkeep files
gitkeep_files = pathlib.Path.cwd().glob("**/.gitkeep")
for gitkeep in gitkeep_files:
    gitkeep.unlink()
