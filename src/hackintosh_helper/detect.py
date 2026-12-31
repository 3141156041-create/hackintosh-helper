# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-16c65321-7ab0fb80
"""Hardware detection: Windows / Linux / macOS. Read-only, never uploads.

Fixes for "auto-detect does nothing" on Windows (windowed exe):
- ONE PowerShell call returning JSON instead of three sequential CIM
  queries (each could time out / fail silently on its own).
- ``stdin=DEVNULL`` + ``CREATE_NO_WINDOW``: a ``--windowed`` PyInstaller
  exe has no console handles; children inheriting them can fail or flash
  a console window.
- Explicit UTF-8 output encoding: Chinese Windows PowerShell emits
  GBK by default, which crashed ``text=True`` decoding and made every
  field come back empty.
- Registry fallback for the CPU name (instant, no subprocess) and
  per-field fallbacks, so one failing query never blanks everything.
- Also detects laptop vs desktop, RAM, motherboard, ethernet and audio,
  which the old version never filled in.
"""
import json
import os
import platform
import re
import subprocess

# SMBIOS chassis types that mean "laptop" (Win32_SystemEnclosure).
_LAPTOP_CHASSIS = {8, 9, 10, 11, 12, 14, 18, 21, 30, 31, 32}
_VIRTUAL_GPU = ("virtual", "basic display", "remote", "microsoft basic",
                "vmware", "virtualbox", "parsec", "idd", "citrix")


def _run(cmd, timeout=25):
    """Run a command, return stdout text; '' on any failure. Never raises."""
    kw = {}
    if os.name == "nt":
        kw["creationflags"] = getattr(subprocess, "CREATE_NO_WINDOW", 0)
    try:
        r = subprocess.run(cmd, shell=isinstance(cmd, str),
                           stdin=subprocess.DEVNULL,
                           capture_output=True, timeout=timeout, **kw)
        return r.stdout.decode("utf-8", errors="replace").strip()
    except Exception:
        return ""


def clean_name(name):
    """Tidy a hardware name for display + rule matching."""
    s = re.sub(r"\s+", " ", str(name or "")).strip()
    s = s.replace("(R)", "").replace("(TM)", "").replace("®", "").replace("™", "")
    s = re.sub(r"\s+CPU\s*@.*$", "", s, flags=re.I)
    s = re.sub(r"\s*@\s*[\d.]+\s*GHz.*$", "", s, flags=re.I)
    return s.strip(" ;,")


def _pick_gpu(names):
    """Prefer a real discrete/integrated GPU over virtual display adapters."""
    cleaned = [clean_name(n) for n in names if clean_name(n)]
    real = [n for n in cleaned
            if not any(v in n.lower() for v in _VIRTUAL_GPU)]
    return "; ".join(real or cleaned)


def _pick_wifi(names):
    cleaned = [clean_name(n) for n in names if clean_name(n)]
    wifi = [n for n in cleaned if re.search(
        r"wi-?fi|wireless|wlan|802\.11|ax2\d\d|ax1\d\d|8265|9560|9260|"
        r"bcm943|dw1[58]\d\d|rtl88|rtl8852|mt79|killer", n, re.I)]
    return "; ".join(wifi or cleaned)


def _empty(osname):
    return {"os": osname, "cpu": "", "gpu": "", "wifi": "", "ethernet": "",
            "audio": "", "motherboard": "", "ram_gb": 0, "model": "",
            "laptop": False, "detected": False}


# ---------------------------------------------------------------- Windows
_PS_SCRIPT = r"""
[Console]::OutputEncoding=[Text.Encoding]::UTF8
$ErrorActionPreference='SilentlyContinue'
$cs=Get-CimInstance Win32_ComputerSystem
$enc=Get-CimInstance Win32_SystemEnclosure | Select-Object -First 1
$bb=Get-CimInstance Win32_BaseBoard | Select-Object -First 1
[pscustomobject]@{
 cpu=(Get-CimInstance Win32_Processor | Select-Object -First 1).Name
 gpu=@(Get-CimInstance Win32_VideoController | ForEach-Object {$_.Name})
 net=@(Get-CimInstance Win32_NetworkAdapter | Where-Object {$_.PhysicalAdapter} | ForEach-Object {$_.Name})
 audio=@(Get-CimInstance Win32_SoundDevice | ForEach-Object {$_.Name})
 board=(($bb.Manufacturer+' '+$bb.Product).Trim())
 ram=[math]::Round($cs.TotalPhysicalMemory/1GB)
 model=(($cs.Manufacturer+' '+$cs.Model).Trim())
 chassis=@($enc.ChassisTypes)
 pc_type=$cs.PCSystemType
} | ConvertTo-Json -Compress
"""


def _win_registry_cpu():
    try:
        import winreg
        key = winreg.OpenKey(
            winreg.HKEY_LOCAL_MACHINE,
            r"HARDWARE\DESCRIPTION\System\CentralProcessor\0")
        return clean_name(winreg.QueryValueEx(key, "ProcessorNameString")[0])
    except Exception:
        return ""


def _parse_windows_json(text):
    """Parse the PowerShell JSON payload into the hw dict (testable)."""
    hw = _empty("Windows")
    try:
        d = json.loads(text[text.index("{"):text.rindex("}") + 1])
    except Exception:
        return hw
    hw["cpu"] = clean_name(d.get("cpu"))
    gpu = d.get("gpu") or []
    hw["gpu"] = _pick_gpu(gpu if isinstance(gpu, list) else [gpu])
    net = d.get("net") or []
    net = net if isinstance(net, list) else [net]
    hw["wifi"] = _pick_wifi(net)
    eth = [clean_name(n) for n in net if re.search(
        r"ethernet|gbe|i2\d\d|rtl81|realtek.*(gbe|ethernet)|killer e",
        str(n), re.I)]
    hw["ethernet"] = "; ".join(eth)
    audio = d.get("audio") or []
    hw["audio"] = "; ".join(clean_name(a) for a in
                            (audio if isinstance(audio, list) else [audio])
                            if clean_name(a))
    hw["motherboard"] = clean_name(d.get("board"))
    hw["model"] = clean_name(d.get("model"))
    try:
        hw["ram_gb"] = int(d.get("ram") or 0)
    except (TypeError, ValueError):
        pass
    chassis = d.get("chassis") or []
    if not isinstance(chassis, list):
        chassis = [chassis]
    # PCSystemType: 1=desktop, 2=mobile/laptop
    hw["laptop"] = bool({int(c) for c in chassis
                         if str(c).isdigit()} & _LAPTOP_CHASSIS) \
        or d.get("pc_type") == 2
    return hw


def _detect_windows():
    hw = _parse_windows_json(_run(
        ["powershell", "-NoProfile", "-NonInteractive",
         "-ExecutionPolicy", "Bypass", "-Command", _PS_SCRIPT], timeout=40))
    if not hw["cpu"]:  # registry is instant and cannot time out
        hw["cpu"] = _win_registry_cpu()
    if not hw["gpu"]:
        hw["gpu"] = _pick_gpu(_run(
            "powershell -NoProfile -NonInteractive -Command "
            "\"(Get-CimInstance Win32_VideoController).Name\"").splitlines())
    if not hw["wifi"]:
        hw["wifi"] = _pick_wifi(_run(
            "powershell -NoProfile -NonInteractive -Command "
            "\"(Get-NetAdapter -Physical).InterfaceDescription\"").splitlines())
    return hw


# ------------------------------------------------------------------ Linux
def _linux_cpu():
    try:
        with open("/proc/cpuinfo", encoding="utf-8", errors="replace") as f:
            for line in f:
                if line.lower().startswith("model name"):
                    return clean_name(line.split(":", 1)[1])
    except OSError:
        pass
    out = _run("lscpu")
    m = re.search(r"Model name:\s*(.+)", out)
    return clean_name(m.group(1)) if m else clean_name(platform.processor())


def _detect_linux():
    hw = _empty("Linux")
    hw["cpu"] = _linux_cpu()
    pci = _run("lspci").splitlines()
    gpu, wifi, eth, audio = [], [], [], []
    for line in pci:
        name = clean_name(re.sub(r"^[\w:.]+\s+", "", line))
        low = line.lower()
        if re.search(r"vga|3d controller|display controller", low):
            gpu.append(re.sub(r"^.*controller:\s*", "", name, flags=re.I))
        elif "network controller" in low or "wireless" in low:
            wifi.append(re.sub(r"^Network controller:\s*", "", name, flags=re.I))
        elif "ethernet controller" in low:
            eth.append(re.sub(r"^Ethernet controller:\s*", "", name, flags=re.I))
        elif "audio device" in low:
            audio.append(re.sub(r"^Audio device:\s*", "", name, flags=re.I))
    hw["gpu"] = _pick_gpu(gpu)
    hw["wifi"] = _pick_wifi(wifi) or "; ".join(eth)
    hw["ethernet"] = "; ".join(eth)
    hw["audio"] = "; ".join(audio)
    try:
        with open("/proc/meminfo", encoding="utf-8") as f:
            m = re.search(r"MemTotal:\s*(\d+)", f.read())
        if m:
            hw["ram_gb"] = round(int(m.group(1)) / 1048576)
    except OSError:
        pass
    for path, key in (("/sys/class/dmi/id/board_vendor", None),
                      ("/sys/class/dmi/id/board_name", None),
                      ("/sys/class/dmi/id/product_name", "model")):
        try:
            val = open(path, encoding="utf-8", errors="replace").read().strip()
        except OSError:
            val = ""
        if key and val:
            hw[key] = clean_name(val)
        elif val:
            hw["motherboard"] = clean_name(hw["motherboard"] + " " + val)
    try:
        chassis = int(open("/sys/class/dmi/id/chassis_type").read().strip())
        hw["laptop"] = chassis in _LAPTOP_CHASSIS
    except (OSError, ValueError):
        hw["laptop"] = os.path.isdir("/sys/class/power_supply/BAT0") or \
            os.path.isdir("/sys/class/power_supply/BAT1")
    return hw


# ------------------------------------------------------------------ macOS
def _detect_macos():
    hw = _empty("Darwin")
    hw["cpu"] = clean_name(_run("sysctl -n machdep.cpu.brand_string"))
    hw["gpu"] = _pick_gpu(re.findall(
        r"Chipset Model:\s*(.+)",
        _run("system_profiler SPDisplaysDataType")))
    hw["wifi"] = _pick_wifi(re.findall(
        r"(?:Card Type|Interfaces):\s*(.+)",
        _run("system_profiler SPAirPortDataType")))
    mem = _run("sysctl -n hw.memsize")
    if mem.isdigit():
        hw["ram_gb"] = round(int(mem) / 1073741824)
    hw["model"] = clean_name(_run("sysctl -n hw.model"))
    hw["laptop"] = "book" in hw["model"].lower()
    return hw


def detect():
    """Detect this computer's hardware. Always returns the full dict;
    ``detected`` is True when at least CPU or GPU was found."""
    osname = platform.system()
    try:
        if osname == "Windows":
            hw = _detect_windows()
        elif osname == "Linux":
            hw = _detect_linux()
        elif osname == "Darwin":
            hw = _detect_macos()
        else:
            hw = _empty(osname)
            hw["cpu"] = clean_name(platform.processor())
    except Exception:
        hw = _empty(osname)
    hw["detected"] = bool(hw["cpu"] or hw["gpu"])
    return hw


def list_removable_drives():
    """Read-only list of removable/USB drives for the install wizard.
    Returns [{name, size_gb, label}]; never writes to any drive."""
    osname = platform.system()
    drives = []
    if osname == "Windows":
        out = _run(
            "powershell -NoProfile -NonInteractive -ExecutionPolicy Bypass "
            "-Command \"[Console]::OutputEncoding=[Text.Encoding]::UTF8;"
            "Get-CimInstance Win32_LogicalDisk -Filter 'DriveType=2' | "
            "ForEach-Object {[pscustomobject]@{name=$_.DeviceID;"
            "size=[math]::Round($_.Size/1GB,1);label=$_.VolumeName}} | "
            "ConvertTo-Json -Compress\"", timeout=30)
        try:
            d = json.loads(out[out.index("{"):out.rindex("}") + 1]
                           if out.count("{") == 1 else
                           out[out.index("["):out.rindex("]") + 1])
            for item in (d if isinstance(d, list) else [d]):
                drives.append({"name": str(item.get("name", "")),
                               "size_gb": item.get("size") or 0,
                               "label": str(item.get("label") or "")})
        except Exception:
            pass
    elif osname == "Linux":
        for line in _run("lsblk -J -o NAME,SIZE,RM,TYPE,LABEL").splitlines():
            pass
        try:
            d = json.loads(_run("lsblk -J -o NAME,SIZE,RM,TYPE,LABEL"))
            for dev in d.get("blockdevices", []):
                if dev.get("rm") and dev.get("type") == "disk":
                    drives.append({"name": "/dev/" + dev.get("name", ""),
                                   "size_gb": dev.get("size", ""),
                                   "label": dev.get("label") or ""})
        except Exception:
            pass
    elif osname == "Darwin":
        for line in _run("diskutil list external physical").splitlines():
            m = re.match(r"(/dev/disk\d+)\s+\(external", line)
            if m:
                drives.append({"name": m.group(1), "size_gb": "", "label": ""})
    return drives
