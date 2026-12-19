"""只读展示 AlphaLab 的研究产物，不反序列化模型或数据集。"""

from vnpy.event import EventEngine
from vnpy.trader.engine import MainEngine
from vnpy.trader.ui import QtWidgets

from .app import AlphaApp, AlphaEngine


class AlphaManager(QtWidgets.QWidget):
    def __init__(self, main_engine: MainEngine, event_engine: EventEngine) -> None:
        super().__init__()
        engine = main_engine.get_engine(AlphaApp.app_name)
        if not isinstance(engine, AlphaEngine):
            raise RuntimeError("Alpha 引擎尚未注册")
        self.engine = engine
        self.setWindowTitle(AlphaApp.display_name)
        self.resize(640, 420)
        layout = QtWidgets.QVBoxLayout(self)
        self.status = QtWidgets.QLabel()
        self.status.setWordWrap(True)
        layout.addWidget(self.status)
        self.tree = QtWidgets.QTreeWidget()
        self.tree.setHeaderLabels(["研究目录", "数量"])
        self.tree.setColumnWidth(0, 480)
        layout.addWidget(self.tree)
        refresh = QtWidgets.QPushButton("刷新目录")
        refresh.clicked.connect(self.refresh)
        layout.addWidget(refresh)
        self.refresh()

    def refresh(self) -> None:
        self.tree.clear()
        try:
            lab = self.engine.lab
            groups = [
                ("数据集", lab.list_all_datasets()),
                ("模型", lab.list_all_models()),
                ("信号", lab.list_all_signals()),
            ]
        except OSError as exc:
            self.status.setText(f"读取研究目录失败：{exc}")
            return
        self.status.setText(f"本地研究目录：{lab.lab_path}")
        for title, names in groups:
            parent = QtWidgets.QTreeWidgetItem(self.tree, [title, str(len(names))])
            for name in sorted(names):
                QtWidgets.QTreeWidgetItem(parent, [name])
            parent.setExpanded(True)
