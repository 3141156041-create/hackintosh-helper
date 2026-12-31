# hackintosh-helper · Assistant de compatibilité Hackintosh en une étape

> 🖥️ **图形窗口版**：下载 Releases 的 `hackintosh-helper-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。

**语言 / Languages:** [中文](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

Saisissez ou détectez votre matériel et sachez en une minute si macOS peut fonctionner, quelle version convient le mieux, comment configurer l'EFI et où télécharger l'installateur.

## Démarrage rapide
```bash
pip install .   # or: PYTHONPATH=src python3 -m hackintosh_helper.cli
hackintosh-helper --lang fr --cpu "Intel Core i5-10400" --gpu "AMD Radeon RX 580" --wifi "Intel AX200"
hackintosh-helper --lang fr --cpu "..." --gpu "..." --download   # official Apple recovery image steps
hackintosh-helper --lang fr --cpu "..." --gpu "..." --usb        # bootable USB steps
```

Ceci est une version courte. Voir le README complet en chinois : [README.md](README.md).

MIT License
