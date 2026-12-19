"""在桌面应用中按需打开本地 Alpha 研究目录。"""

from pathlib import Path

from vnpy.event import EventEngine
from vnpy.trader.app import BaseApp
from vnpy.trader.engine import BaseEngine, MainEngine
from vnpy.trader.utility import get_folder_path

from .lab import AlphaLab


class AlphaEngine(BaseEngine):
    """将主引擎的生命周期与 AlphaLab 的存储目录分开。"""

    def __init__(self, main_engine: MainEngine, event_engine: EventEngine) -> None:
        super().__init__(main_engine, event_engine, AlphaApp.app_name)
        self._lab: AlphaLab | None = None

    @property
    def lab(self) -> AlphaLab:
        if self._lab is None:
            self._lab = AlphaLab(str(get_folder_path("alpha")))
        return self._lab


class AlphaApp(BaseApp):
    app_name = "Alpha"
    app_module = "vnpy.alpha"
    app_path = Path(__file__).resolve().parent
    display_name = "Alpha量化投研"
    engine_class = AlphaEngine
    widget_name = "AlphaManager"
    icon_name = str(app_path.parent / "trader" / "ui" / "ico" / "database.ico")
