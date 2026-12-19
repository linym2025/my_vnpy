"""桌面依赖集成检查。只注册应用，不加载网关或连接账户。"""

import os
import subprocess
import sys
from pathlib import Path


def check_apps() -> None:
    from importlib import import_module

    from myapp.run import register_apps
    from vnpy.trader.engine import MainEngine
    from vnpy.trader.ui import QtWidgets

    app = QtWidgets.QApplication([])
    engine = MainEngine()
    try:
        register_apps(engine)
        assert not engine.gateways
        assert {type(item).__name__ for item in engine.get_all_apps()} == {
            "CtaStrategyApp", "CtaBacktesterApp", "DataManagerApp", "PortfolioStrategyApp",
            "RiskManagerApp", "ScriptTraderApp", "AlphaApp",
        }
        for item in engine.get_all_apps():
            assert isinstance(engine.get_engine(item.app_name), item.engine_class)
            widget = getattr(import_module(item.app_module + ".ui"), item.widget_name)
            assert issubclass(widget, QtWidgets.QWidget)
        app.processEvents()
    finally:
        engine.close()


def test_all_desktop_apps(tmp_path: Path) -> None:
    (tmp_path / ".vntrader").mkdir()
    subprocess.run(
        [sys.executable, "-B", "-c", "from test_all_apps import check_apps; check_apps()"],
        cwd=tmp_path, check=True, timeout=90,
        env={**os.environ, "QT_QPA_PLATFORM": "offscreen", "PYTHONPATH": str(Path(__file__).resolve().parent)},
    )
