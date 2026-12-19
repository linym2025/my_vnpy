"""在无交易网关的隔离子进程验证 Alpha 菜单和研究目录。"""

import os
import subprocess
import sys
from pathlib import Path


def check_alpha() -> None:
    from vnpy.alpha import AlphaApp, AlphaLab, BacktestingEngine, logger
    from vnpy.alpha.app import AlphaEngine
    from vnpy.alpha.ui import AlphaManager
    from vnpy.trader.engine import MainEngine
    from vnpy.trader.ui import MainWindow, QtWidgets
    from vnpy.trader.utility import TEMP_DIR

    assert BacktestingEngine and logger
    assert TEMP_DIR == Path.cwd() / ".vntrader"
    app = QtWidgets.QApplication([])
    engine = MainEngine()
    try:
        alpha = engine.add_app(AlphaApp)
        assert isinstance(alpha, AlphaEngine)
        assert engine.get_engine("Alpha") is alpha
        assert not engine.gateways
        window = MainWindow(engine, engine.event_engine)
        assert not (TEMP_DIR / "alpha").exists()
        assert isinstance(alpha.lab, AlphaLab)
        # 文件名即可列目录，测试不写入或加载模型数据。
        (alpha.lab.dataset_path / "daily.pkl").touch()
        (alpha.lab.model_path / "model.pkl").touch()
        (alpha.lab.model_path / "not-a-signal.parquet").touch()
        (alpha.lab.signal_path / "signal.parquet").touch()
        actions = [
            action for menu in window.menuBar().actions() if menu.menu()
            for action in menu.menu().actions() if action.text() == AlphaApp.display_name
        ]
        assert len(actions) == 1
        actions[0].trigger()
        app.processEvents()
        widget = window.widgets[AlphaApp.app_name]
        assert isinstance(widget, AlphaManager) and widget.isVisible()
        assert [widget.tree.topLevelItem(i).child(0).text(0) for i in range(3)] == [
            "daily", "model", "signal"
        ]
        (alpha.lab.signal_path / "next.parquet").touch()
        widget.refresh()
        assert widget.tree.topLevelItem(2).childCount() == 2
        widget.close()
        window.hide()
    finally:
        engine.close()


def test_alpha_registration(tmp_path: Path) -> None:
    (tmp_path / ".vntrader").mkdir()
    subprocess.run(
        [sys.executable, "-B", "-c", "from test_alpha_integration import check_alpha; check_alpha()"],
        cwd=tmp_path, check=True, timeout=90,
        env={**os.environ, "QT_QPA_PLATFORM": "offscreen", "PYTHONPATH": str(Path(__file__).resolve().parent)},
    )
