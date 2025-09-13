frontend/_init.py                                                                                            # frontend/init_.py

"""
StudyMate Frontend Package
--------------------------
This package contains all Streamlit UI components and pages for StudyMate:

- ui_components: main UI elements (file uploader, query input, display)
- quiz_component: interactive quiz interface

Import like:
from frontend import ui_components, quiz_component
"""

from . import ui_components
from . import quiz_component

_all_ = [
    "ui_components",
    "quiz_component"
]