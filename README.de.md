# hackintosh-helper · Hackintosh-Kompatibilitätshelfer in einem Schritt

> 🖥️ **图形窗口版**：下载 Releases 的 `hackintosh-helper-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。

**语言 / Languages:** [中文](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

Hardware eingeben oder automatisch erkennen und in einer Minute erfahren, ob macOS läuft, welche Version am besten passt, wie das EFI zu konfigurieren ist und wo der Installer herunterzuladen ist.

## Schnellstart
```bash
pip install .   # or: PYTHONPATH=src python3 -m hackintosh_helper.cli
hackintosh-helper --lang de --cpu "Intel Core i5-10400" --gpu "AMD Radeon RX 580" --wifi "Intel AX200"
hackintosh-helper --lang de --cpu "..." --gpu "..." --download   # official Apple recovery image steps
hackintosh-helper --lang de --cpu "..." --gpu "..." --usb        # bootable USB steps
```

Dies ist eine Kurzfassung. Siehe die vollständige chinesische README: [README.md](README.md).

MIT License
