> 🖥️ **简约窗口版**：下载 Releases 的 `hackintosh-helper-windows.exe` 双击打开简约窗口——打开即自动检测这台电脑（CPU/显卡/网卡/内存/主板/笔记本）并给出结论；「安装向导」一键准备：检测→下载官方恢复镜像→生成 EFI 配置（config.plist）→启动 U 盘计划→BIOS 与安装清单，10 大语言。带参数运行仍是原命令行，`--tk` 为旧窗口。

![自动检测](screenshots/window-autodetect.png)

![安装向导](screenshots/window-wizard.png)

# hackintosh-helper · 中文一键黑苹果适配助手


**语言 / Languages:** [中文](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

## 📥 下载直接使用 / Download & run

- **免安装版**：到本仓库 **Releases** 下载 `hackintosh-helper-windows.exe`（Windows）/ `hackintosh-helper-macos` / `hackintosh-helper-linux`，双击即用，无需 Python。
- **源码一键启动**（需 Python 3.10+）：Windows 双击 `start-windows.bat`，macOS 双击 `start-mac.command`，Linux 运行 `./start-linux.sh`。
- 打包与发布说明见 [PACKAGING.md](PACKAGING.md)。


输入/检测你的硬件，一分钟告诉你：**能不能装、装哪个版本最省心、EFI该怎么配、安装包从哪下**。

> ⚠️ 黑苹果非苹果官方支持，不保证一次成功。先备份数据。macOS使用请遵守Apple软件许可。本工具**不打包、不分发macOS镜像**，下载走Apple官方恢复服务器。

## 和现有工具的区别
| | OpCore-Simplify | Hackbook | 本工具 |
|---|---|---|---|
| 语言 | 英文 | 英文 | **10种语言向导**（zh-CN/en/ja/ko/es/fr/de/pt/ru/ar） |
| 定位 | 全自动生成完整EFI（重、黑盒） | 全流程英文App | **轻量判断+建议，先说清能不能装** |
| 依赖 | 多 | 多 | **零依赖，纯Python标准库** |
| 安装包 | 需另行准备 | 内置制作 | **推荐最适配版本+官方恢复镜像一键下载命令** |

我们不替代Dortania指南和OpCore-Simplify：先用本工具判断值不值得折腾、避开硬件坑，再按报告配EFI。

## 快速开始
```bash
pip install .   # 或直接 PYTHONPATH=src python3 -m hackintosh_helper.cli
hackintosh-helper                                  # 自动检测本机硬件(Win/Linux/macOS)
hackintosh-helper --cpu "Intel Core i5-10400" --gpu "AMD Radeon RX 580" --wifi "Intel AX200"
hackintosh-helper --cpu "..." --gpu "..." --download          # 显示官方恢复镜像下载步骤
hackintosh-helper --cpu "..." --gpu "..." --download --yes    # 执行下载(Apple官方源)
hackintosh-helper --cpu "..." --gpu "..." --usb               # 启动U盘制作步骤
hackintosh-helper --lang en --cpu "Intel Core i5-10400" --gpu "AMD Radeon RX 580" --wifi "Intel AX200"  # English report
hackintosh-helper --lang ja --cpu "..." --gpu "..."           # 日本語レポート（--lang 可选 zh-CN/en/ja/ko/es/fr/de/pt/ru/ar）
```
生成 `hackintosh-report/适配报告.md`（兼容保留）+ `report.<lang>.md`（同一份本地化报告）+ `config.plist`骨架 + `result.json`。语言默认按环境变量 `HACKINTOSH_HELPER_LANG`/`LC_ALL`/`LANG` 检测，无则中文（zh-CN）；`--lang` 可覆盖，支持 `en_US.UTF-8` 等形式。

## 功能
- 🌐 10种语言：中文、英文、日文、韩文、西班牙文、法文、德文、葡萄牙文、俄文、阿拉伯文（报告、CLI提示与帮助全本地化）
- 🔍 硬件检测：Windows(PowerShell CIM)/Linux(lscpu+lspci)/macOS(sysctl)，也可手动输入
- ✅ 兼容判断：CPU/GPU/网卡三档结论（能装/打补丁/过不了），如RTX显卡、RX7000、Xe核显直接劝退
- 🍎 最适配版本：不是最新最省心——博通卡→Ventura、GTX10系→High Sierra、主流组合→Sonoma
- 🛠 EFI建议：SMBIOS机型、kext清单及顺序、ACPI SSDT、boot-args、BIOS设置、config.plist骨架
- ⬇️ 安装包一体：通过OpenCore官方macrecovery从Apple恢复服务器下载官方恢复镜像 + 启动U盘制作向导（格式化默认不自动执行）

## 示例
见 `examples/demo-report/适配报告.md`（i5-10400+RX580+AX200）。

## 路线图
- [ ] 声卡Codec/有线网卡/硬盘型号识别
- [ ] 一键下载OpenCore+kext并组装完整EFI目录
- [ ] 图形界面向导
- [ ] 常见卡logo/五国错误中文排查

## 参考
Dortania OpenCore Install Guide、OpCore-Simplify、Hackbook 的公开兼容性结论（保守取舍，社区实验驱动不计入推荐）。

MIT License

## Copyright & License

Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create). Licensed under the MIT License (see
`LICENSE`); copyright notice and watermark (`MUSE-WM-16c65321-7ab0fb80`) must be retained.
Name/icon are not licensed under MIT. See `NOTICE.md`; verify integrity
with `python pack_entry.py --verify-integrity`.
