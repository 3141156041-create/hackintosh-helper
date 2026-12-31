# hackintosh-helper · Asistente de compatibilidad Hackintosh en un paso

> 🖥️ **图形窗口版**：下载 Releases 的 `hackintosh-helper-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。

**语言 / Languages:** [中文](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

Introduce o detecta tu hardware y descubre en un minuto si macOS puede funcionar, qué versión encaja mejor, cómo configurar el EFI y dónde descargar el instalador.

## Inicio rápido
```bash
pip install .   # or: PYTHONPATH=src python3 -m hackintosh_helper.cli
hackintosh-helper --lang es --cpu "Intel Core i5-10400" --gpu "AMD Radeon RX 580" --wifi "Intel AX200"
hackintosh-helper --lang es --cpu "..." --gpu "..." --download   # official Apple recovery image steps
hackintosh-helper --lang es --cpu "..." --gpu "..." --usb        # bootable USB steps
```

Esta es una versión breve. Consulta el README completo en chino: [README.md](README.md).

MIT License
