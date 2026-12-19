"""
小马哥哥量化交易系统启动文件
基于VeighNa框架的定制化量化交易平台
"""

import sys
from pathlib import Path

# 添加项目根目录到Python路径
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from vnpy.event import EventEngine
from vnpy.trader.engine import MainEngine
from vnpy.trader.ui import MainWindow, create_qapp

# 条件导入网关模块
try:
    from vnpy_qmt import QmtGateway
    QMT_AVAILABLE = True
except ImportError as e:
    print(f"QMT网关不可用: {e}")
    QMT_AVAILABLE = False

try:
    from vnpy_ctp import CtpGateway
    CTP_AVAILABLE = True
except ImportError as e:
    print(f"CTP网关不可用: {e}")
    CTP_AVAILABLE = False

# 应用模块导入
from vnpy_ctastrategy import CtaStrategyApp
from vnpy_ctabacktester import CtaBacktesterApp
from vnpy_datamanager import DataManagerApp

# 桌面必需的应用模块
from vnpy_portfoliostrategy import PortfolioStrategyApp
from vnpy_riskmanager import RiskManagerApp
from vnpy_scripttrader import ScriptTraderApp


def register_apps(main_engine: MainEngine) -> None:
    """注册必需组件。只在缺少可选研究依赖时省略 Alpha。"""
    for app in (
        CtaStrategyApp, CtaBacktesterApp, DataManagerApp,
        PortfolioStrategyApp, RiskManagerApp, ScriptTraderApp,
    ):
        main_engine.add_app(app)

    try:
        from vnpy.alpha import AlphaApp
    except ModuleNotFoundError as exc:
        if exc.name not in {"polars", "scipy", "sklearn", "pyarrow"}:
            raise
        print(f"Alpha 研究目录未加载，缺少 {exc.name}，请安装 alpha 可选依赖")
        return
    main_engine.add_app(AlphaApp)


def main() -> None:
    """主函数 - 小马哥哥量化交易系统启动入口"""
    print("=" * 50)
    print("🚀 小马哥哥量化交易系统 V0.9")
    print("📈 基于VeighNa框架的专业量化交易平台")
    print("=" * 50)

    try:
        # 创建Qt应用
        qapp = create_qapp()

        # 创建核心引擎
        event_engine = EventEngine()
        main_engine = MainEngine(event_engine)

        # 添加QMT网关（如果可用）
        if QMT_AVAILABLE:
            main_engine.add_gateway(QmtGateway)
            print("✓ QMT交易网关已加载")
        else:
            print("⚠ QMT交易网关未加载")

        # 添加CTP网关（如果可用）
        if CTP_AVAILABLE:
            main_engine.add_gateway(CtpGateway)
            print("✓ CTP期货交易网关已加载")
        else:
            print("⚠ CTP期货交易网关未加载")

        register_apps(main_engine)
        print("已注册网关（尚未验证连接）", list(main_engine.gateways))
        print("已注册应用", list(main_engine.apps))

        # 创建并显示主窗口
        main_window = MainWindow(main_engine, event_engine)
        main_window.showMaximized()

        # 运行应用
        sys.exit(qapp.exec())

    except Exception as e:
        print(f"\n❌ 系统启动失败: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
