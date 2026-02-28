"""
小马哥哥量化交易系统启动文件
基于VeighNa框架的定制化量化交易平台
"""

import sys
import os
from pathlib import Path

# 添加项目根目录到Python路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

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

# 新增的应用模块（已验证可正常导入）
from vnpy_portfoliostrategy import PortfolioStrategyApp
from vnpy_riskmanager import RiskManagerApp
from vnpy_scripttrader import ScriptTraderApp

# Alpha量化模块（自定义模块，可能存在导入问题）
try:
    from vnpy.alpha import AlphaApp
    ALPHA_AVAILABLE = True
except ImportError as e:
    print(f"Alpha量化模块不可用: {e}")
    ALPHA_AVAILABLE = False
except AttributeError as e:
    print(f"Alpha量化模块类不存在: {e}")
    ALPHA_AVAILABLE = False


def main():
    """主函数 - 小马哥哥量化交易系统启动入口"""
    print("=" * 50)
    print("🚀 小马哥哥量化交易系统 V1.0")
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
        
        # 添加核心应用模块
        main_engine.add_app(CtaStrategyApp)
        main_engine.add_app(CtaBacktesterApp)
        main_engine.add_app(DataManagerApp)
        
        # 添加新增应用模块
        main_engine.add_app(PortfolioStrategyApp)
        print("✓ 组合策略模块已加载")
        
        main_engine.add_app(RiskManagerApp)
        print("✓ 风险管理模块已加载")
        
        main_engine.add_app(ScriptTraderApp)
        print("✓ 脚本交易模块已加载")
        
        # 添加Alpha量化投研模块（如果可用）
        if ALPHA_AVAILABLE:
            main_engine.add_app(AlphaApp)
            print("✓ Alpha量化投研模块已加载")
        else:
            print("⚠ Alpha量化投研模块未加载")
        
        print("\n📋 系统模块加载完成:")
        print(f"  • 交易网关: {len(main_engine.gateways)} 个")
        print(f"  • 应用模块: {len(main_engine.apps)} 个")
        
        # 创建并显示主窗口
        main_window = MainWindow(main_engine, event_engine)
        main_window.showMaximized()
        
        print("\n✅ 小马哥哥量化交易系统启动成功！")
        print("💡 提示: 窗口标题已更新为 '小马哥哥量化交易系统V1.0'")
        print("📊 可用交易接口:")
        if QMT_AVAILABLE:
            print("   • QMT: 股票、ETF、可转债等证券交易")
        if CTP_AVAILABLE:
            print("   • CTP: 期货、期权等衍生品交易")
        print("🔧 可用功能模块:")
        print("   • CTA策略: 经典趋势跟踪策略")
        print("   • 回测系统: 策略历史性能验证")
        print("   • 数据管理: 行情数据导入导出")
        print("   • 组合策略: 多品种组合交易策略")
        print("   • 风险管理: 实时风控和限额管理")
        print("   • 脚本交易: REPL模式程序化交易")  # 现在这里会正确显示了！
        if ALPHA_AVAILABLE:
            print("   • Alpha投研: AI量化因子研究")
        
        # 运行应用
        sys.exit(qapp.exec())
        
    except Exception as e:
        print(f"\n❌ 系统启动失败: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()