# hackintosh-helper · 원스텝 Hackintosh 호환성 도우미

> 🖥️ **图形窗口版**：下载 Releases 的 `hackintosh-helper-windows.exe` 后**双击即打开窗口**，填好点按钮就能用，无需命令行；带参数运行仍是原命令行。源码双击 `start-windows.bat` / `start-mac.command` 也打开窗口。

**语言 / Languages:** [中文](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

하드웨어를 입력하거나 자동 감지해 macOS 설치 가능 여부, 가장 적합한 버전, EFI 설정 방법, 설치 프로그램 다운로드 위치를 1분 만에 알려줍니다.

## 빠른 시작
```bash
pip install .   # or: PYTHONPATH=src python3 -m hackintosh_helper.cli
hackintosh-helper --lang ko --cpu "Intel Core i5-10400" --gpu "AMD Radeon RX 580" --wifi "Intel AX200"
hackintosh-helper --lang ko --cpu "..." --gpu "..." --download   # official Apple recovery image steps
hackintosh-helper --lang ko --cpu "..." --gpu "..." --usb        # bootable USB steps
```

이 문서는 요약본입니다. 전체 중국어 README는 [README.md](README.md)를 참고하세요.

MIT License
