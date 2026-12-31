# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-16c65321-7ab0fb80
"""最适配macOS版本推荐 + Apple官方恢复镜像下载/启动U盘制作。

合规边界: 本工具不打包、不分发macOS镜像; 下载走Apple官方恢复服务器
(通过OpenCore官方macrecovery脚本), 用户需遵守Apple软件许可。
制作U盘会格式化目标盘, 默认dry-run, 必须显式确认。
"""
import subprocess, sys
from pathlib import Path

# SMBIOS -> (board-id, 推荐macOS) 常用机型
BOARDS={
 "iMac20,1":("Mac-53FDB3D8DB8CA971","Sonoma 14"),
 "iMac19,1":("Mac-AA95B1DDAB278B95","Sonoma 14"),
 "MacPro7,1":("Mac-27AD2F918AE68F61","Sonoma 14"),
 "MacBookPro16,1":("Mac-53FDB3D8DB8CA971","Sonoma 14"),
 "MacBookPro15,1":("Mac-937A206F2EE63C01","Ventura 13"),
}
MACRECOVERY_URL="https://raw.githubusercontent.com/acidanthera/OpenCorePkg/master/Utilities/macrecovery/macrecovery.py"

def recommend_macos(cpu,gpu,wifi=""):
    """按硬件给最适配(最省心)版本, 不是最新。"""
    c,g=(cpu or "").lower(),(gpu or "").lower()
    if "gtx 9" in g or "gtx 10" in g:
        return {"version":"High Sierra 10.13.6","why":"NVIDIA Maxwell/Pascal只有该版本官方驱动","alt":"或换AMD免驱卡上Sonoma"}
    if "gtx 6" in g or "gtx 7" in g:
        return {"version":"Monterey 12","why":"Kepler免驱上限","alt":"更高需OCLP补丁"}
    if "bcm943" in (wifi or "").lower() or "broadcom" in (wifi or "").lower():
        return {"version":"Ventura 13","why":"博通无线免驱上限, Sonoma后需OCLP打补丁","alt":"不在乎隔空投送可上Sonoma+OCLP"}
    if "ryzen" in c:
        return {"version":"Sonoma 14","why":"AMD补丁成熟, 避开最新版初期坑","alt":"Sequoia 15亦可, 先查补丁更新"}
    return {"version":"Sonoma 14","why":"Intel 8-10代+AMD免驱卡最成熟组合","alt":"Sequoia 15/Tahoe 26为Intel末代, 稳定后再升"}

def download_command(smbios,out_dir="macos-recovery"):
    board=BOARDS.get(smbios,BOARDS["iMac20,1"])[0]
    return [sys.executable,"macrecovery.py","-b",board,"-m","00000000000000000","-o",out_dir,"download"]

def fetch_macrecovery(dest="."):
    """从OpenCore官方仓库下载macrecovery.py(不是macOS镜像本身)。"""
    import urllib.request
    p=Path(dest)/"macrecovery.py"
    urllib.request.urlretrieve(MACRECOVERY_URL,p)
    return p

def download_recovery(smbios,out_dir="macos-recovery",dry_run=True):
    cmd=download_command(smbios,out_dir)
    if dry_run:
        return {"dry_run":True,"steps":[f"下载OpenCore官方macrecovery.py: {MACRECOVERY_URL}",
                "运行: "+" ".join(cmd),"镜像从Apple官方恢复服务器下载, 约600MB恢复镜像, 安装时联网拉取完整系统"]}
    fetch_macrecovery(".")
    r=subprocess.run(cmd,capture_output=True,text=True)
    return {"dry_run":False,"returncode":r.returncode,"stdout":r.stdout[-2000:],"stderr":r.stderr[-2000:]}

def usb_plan(osname,disk=""):
    """启动U盘制作计划(不自动执行格式化)。"""
    if osname=="Darwin":
        return ["准备16GB+U盘, 备份数据","磁盘工具抹掉为GUID+Mac OS扩展(日志式), 命名MyVolume",
                "下载完整安装器后运行: sudo /Applications/Install\\ macOS\\ Sonoma.app/Contents/Resources/createinstallmedia --volume /Volumes/MyVolume",
                "把生成的EFI文件夹拷到U盘EFI分区"]
    if osname=="Windows":
        return ["准备16GB+U盘, 备份数据","用恢复镜像: 先按download步骤拿到BaseSystem.dmg/chunklist",
                "用Rufus/balenaEtcher等工具把恢复镜像写入U盘(会清空U盘, 务必选对盘)",
                "用DiskGenius挂载U盘EFI分区, 把生成的EFI文件夹拷进去","BIOS选U盘UEFI启动"]
    return ["准备16GB+U盘, 备份数据","lsblk确认U盘设备名(选错会毁数据!)",
            "恢复镜像写入需dmg2img转换后dd, 或在Windows/macOS上制作","把EFI文件夹拷到U盘EFI分区"]
