# 自定义 vn.py 桌面入口

在仓库根目录使用独立 Python 环境。开发验证使用 Windows 和 Python 3.13。安装依赖后先做离线验证。

    python -m pip install -e ".[desktop,alpha]" pytest
    python -m pytest -q tests test_alpha_integration.py test_all_apps.py
    python find_data_path.py

从源码运行桌面应用的命令为 python myapp/run.py。QMT 和 CTP 网关需另行安装各自适配器。启动日志仅说明已注册的模块，账户登录、行情可用性和交易权限需要单独确认。

Alpha 菜单展示本地 .vntrader/alpha 下的数据集、模型和信号文件名。菜单不反序列化研究文件，不生成交易指令。当前工作目录存在 .vntrader 时优先使用该目录，否则使用用户目录。研究和回测 API 仍由 vnpy.alpha 导出。

桌面集成测试在独立的临时 .vntrader 中运行，使用离屏 Qt，不注册网关。它们不证明真实行情、数据库或委托通道可用。
