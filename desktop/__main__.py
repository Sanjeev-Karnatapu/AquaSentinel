"""Entry point:  python -m desktop

Fully offline, exactly like the Streamlit dashboard: the twin, the pretrained weights and the
cached real-data manifest all live on disk and nothing here touches the network. If ``models/``
is empty the app still runs, with the perception layer degraded to the rule-based risk function
and no forecast overlay, and says so in the sidebar rather than failing.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from PySide6.QtWidgets import QApplication  # noqa: E402

from desktop.theme import STYLESHEET, configure_pyqtgraph  # noqa: E402


def main() -> int:
    # pyqtgraph reads its config at widget-construction time, so this must run before the
    # window is built.
    configure_pyqtgraph()

    app = QApplication(sys.argv)
    app.setApplicationName("AI-Driven Smart Aquaculture Monitoring and Risk Prediction System")
    app.setOrganizationName("AquaSentinel")
    app.setStyleSheet(STYLESHEET)

    from desktop.main_window import MainWindow

    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
