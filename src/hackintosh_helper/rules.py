# Copyright (c) 2026 离雨 / Muse (GitHub: 3141156041-create)
# SPDX-License-Identifier: MIT · Watermark: MUSE-WM-16c65321-7ab0fb80
"""Compatibility rules (conservative, Dortania-based)."""
import re
from dataclasses import dataclass, field

@dataclass
class Verdict:
    component: str; name: str; level: str  # good|fixable|blocked|unknown
    detail: str; kexts: list = field(default_factory=list); notes: list = field(default_factory=list)

def _has(s, *keys): return any(k.lower() in s.lower() for k in keys)

def check_cpu(name):
    s=name or ""
    m=re.search(r'i[3579][-\s]?(\d{4,5})',s,re.I)
    if _has(s,"ryzen","threadripper"):
        return Verdict("CPU",s,"fixable","AMD Ryzen台式机可用，需AMD Vanilla内核补丁；核显APU无官方驱动",["AppleMCEReporterDisabler"],["需按核心数改补丁","虚拟化/Adobe等有已知问题"])
    if m:
        model=m.group(1); gen=int(model[:2]) if len(model)==5 else int(model[:1])
        if gen<=3: return Verdict("CPU",s,"blocked","3代及更早无AVX2，新系统装不了")
        if 4<=gen<=10: return Verdict("CPU",s,"good",f"Intel {gen}代，黑苹果主力区间，核显免驱")
        return Verdict("CPU",s,"fixable",f"Intel {gen}代CPU可用需仿冒/补丁，但核显(Xe)无官方驱动，必须配AMD独显",notes=["显示线插独显"])
    if _has(s,"core ultra"): return Verdict("CPU",s,"fixable","Core Ultra需补丁，核显不支持，配AMD独显")
    if _has(s,"pentium","celeron"): return Verdict("CPU",s,"blocked","奔腾/赛扬核显不支持，不推荐")
    return Verdict("CPU",s or "未知","unknown","无法识别CPU型号，请手动核对")

def check_gpu(name,cpu=""):
    s=name or ""
    if _has(s,"rx 4","rx 5","rx vega","vega 56","vega 64","rx 5500","rx 5600","rx 5700","rx 6600","rx 6800","rx 6900","radeon vii"):
        if _has(s,"rx 6400","rx 6500","rx 6700","rx 6750"): pass
        else: return Verdict("GPU",s,"good","AMD免驱卡，插上就能用",["WhateverGreen"])
    if _has(s,"rx 6400","rx 6500","rx 6700","rx 6750"): return Verdict("GPU",s,"blocked","该AMD卡无官方驱动(社区方案不稳定)，不推荐")
    if _has(s,"rx 7","rx 9","9070","9060"): return Verdict("GPU",s,"blocked","AMD RX7000系及更新无macOS驱动")
    if _has(s,"rtx","gtx 16"): return Verdict("GPU",s,"blocked","NVIDIA图灵及更新无官方驱动，macOS侧请用核显/AMD卡",notes=["社区实验驱动不计入推荐"])
    if _has(s,"gtx 10","gtx 9"): return Verdict("GPU",s,"fixable","NVIDIA Maxwell/Pascal仅High Sierra官方驱动，新系统需OCLP补丁")
    if _has(s,"gtx 6","gtx 7","kepler"): return Verdict("GPU",s,"fixable","Kepler免驱至Monterey，更高需OCLP")
    if _has(s,"uhd 6","uhd630","iris plus","hd graphics 5","hd graphics 6","uhd 620"): return Verdict("GPU",s,"good","Intel核显免驱",["WhateverGreen"])
    if _has(s,"uhd 7","iris xe","arc"): return Verdict("GPU",s,"blocked","Intel Xe/Arc核显独显无官方驱动")
    if _has(s,"radeon graphics","radeon(tm) graphics") or (_has(s,"vega") and _has(cpu,"ryzen")): return Verdict("GPU",s,"blocked","AMD APU核显无官方驱动")
    return Verdict("GPU",s or "未知","unknown","无法识别显卡，请手动核对")

def check_wifi(name):
    s=name or ""
    if _has(s,"ax200","ax201","ax210","ax211","8265","9560","9260","intel wi","intel wireless"): return Verdict("网卡",s,"fixable","Intel无线可用itlwm/AirportItlwm，无隔空投送",["AirportItlwm","IntelBluetoothFirmware","BlueToolFixup"])
    if _has(s,"bcm94360","bcm94352","dw1820","dw1560","broadcom"): return Verdict("网卡",s,"fixable","博通卡Ventura前免驱，Sonoma后需OCLP打补丁",["AirportBrcmFixup"])
    if _has(s,"mediatek","mt792","mt79","qualcomm","qca","atheros"): return Verdict("网卡",s,"blocked","联发科/高通无线无macOS驱动，建议换Intel AX200或用有线")
    if _has(s,"killer wi","killer wireless"): return Verdict("网卡",s,"fixable","Killer无线多为Intel马甲，可用itlwm/AirportItlwm",["AirportItlwm","IntelBluetoothFirmware","BlueToolFixup"])
    if _has(s,"realtek","rtl8821","rtl8723","rtl8852"): return Verdict("网卡",s,"blocked","Realtek无线基本无驱动，建议换Intel AX200或用有线")
    if _has(s,"i219","i210","i225","intel ethernet"): return Verdict("网卡",s,"good","Intel有线网卡好驱动",["IntelMausi"])
    if _has(s,"rtl8111","rtl8125","realtek ethernet","gbe"): return Verdict("网卡",s,"fixable","Realtek有线需驱动",["RealtekRTL8111"])
    return Verdict("网卡",s or "未知","unknown","无法识别网卡")

def overall(verdicts):
    levels=[v.level for v in verdicts]
    if "blocked" in levels: return "blocked","有硬件过不了关，先换件/降版本再折腾"
    if "unknown" in levels: return "unknown","有硬件没识别出来，手动核对后再判断"
    if "fixable" in levels: return "fixable","能装，但有几处要打补丁/注意"
    return "good","硬件很适合，可以开始做EFI"

def smbios(cpu,gpu,laptop=False):
    s=(cpu or "").lower()
    if laptop: return "MacBookPro16,1"
    if "ryzen" in s or "i9" in s: return "MacPro7,1"
    return "iMac20,1"

BASE_KEXTS=["Lilu","VirtualSMC","WhateverGreen","AppleALC","NVMeFix","USBToolBox","UTBMap(需自制USB映射)"]
def suggest(cpu,gpu,wifi,laptop=False):
    vs=[check_cpu(cpu),check_gpu(gpu,cpu),check_wifi(wifi)]
    kexts=list(BASE_KEXTS)
    for v in vs:
        for k in v.kexts:
            if k not in kexts: kexts.append(k)
    if laptop: kexts+=["VoodooPS2Controller","ECEnabler","SMCBatteryManager"]
    if "ryzen" in (cpu or "").lower(): kexts.append("AppleMCEReporterDisabler")
    return {"verdicts":vs,"overall":overall(vs),"smbios":smbios(cpu,gpu,laptop),
            "kexts":kexts,"boot_args":"-v debug=0x100 keepsyms=1 alcid=1",
            "acpi":["SSDT-EC-USBX","SSDT-PLUG(台式机)","SSDT-AWAC(300系+主板)"],
            "bios":["关闭CSM/Secure Boot","开启Above 4G Decoding","关闭CFG Lock(或开AppleXcpmCfgLock)","SATA设AHCI","关闭Fast Boot/Serial Port","DVMT预分配64MB+" ]}
