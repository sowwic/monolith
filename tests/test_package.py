import monolith
from PySide6 import QtWidgets


def test_package_imports():
    assert monolith.__name__ == "monolith"


def test_qt_application(qtbot):
    widget = QtWidgets.QWidget()
    qtbot.addWidget(widget)
    assert not widget.isVisible()
