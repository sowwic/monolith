# Common targets come from sowwic/makefiles, fetched into .make/ (commit it). `make update-make` fetches them again.
APP_NAME = monolith
PACKAGE_NAME = monolith
RELEASE_BRANCH ?= main
DEVELOP_BRANCH ?= develop
PYTEST_CMD = QT_QPA_PLATFORM=offscreen uv run pytest tests
BUILD_PREREQS = qrc

MAKEFILES_REF ?= v1
MAKEFILES_URL ?= https://raw.githubusercontent.com/sowwic/makefiles/$(MAKEFILES_REF)
MAKEFILES_MODULES = general/python general/repo general/qt

.make/%.mk:
	@mkdir -p $(dir $@)
	@curl -fsSL $(MAKEFILES_URL)/$*.mk -o $@
include $(MAKEFILES_MODULES:%=.make/%.mk)
