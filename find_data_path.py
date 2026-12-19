"""只读定位 VeighNa 本机目录，不加载交易应用、凭据或数据库。"""

import os
from pathlib import Path


def trader_dir(cwd: Path, home: Path) -> Path:
    """与 vnpy.trader.utility 的当前目录优先规则一致，不创建目录。"""
    local = cwd / ".vntrader"
    return local if local.is_dir() else home / ".vntrader"


def main() -> None:
    folder = trader_dir(Path.cwd(), Path.home())
    print("当前启动位置对应的配置目录", folder)
    print("配置目录存在", folder.is_dir())
    print("本地默认数据库文件存在", (folder / "database.db").is_file())
    print("Alpha 研究目录存在", (folder / "alpha").is_dir())
    for name in ("VNPY_DATA_PATH", "VNPY_HOME", "VNTRADER_ROOT"):
        if os.getenv(name):
            print(name, "已设置，仅供排查，实际数据位置取决于插件配置")


if __name__ == "__main__":
    main()
