"""Hardware detection: Windows PowerShell / Linux lspci / macOS sysctl. Read-only."""
import platform, subprocess

def _run(cmd):
    try: return subprocess.run(cmd,shell=True,capture_output=True,text=True,timeout=15).stdout.strip()
    except Exception: return ""

def detect():
    osname=platform.system(); hw={"os":osname,"cpu":"","gpu":"","wifi":""}
    if osname=="Windows":
        hw["cpu"]=_run('powershell -NoProfile -Command "(Get-CimInstance Win32_Processor).Name"')
        hw["gpu"]=_run('powershell -NoProfile -Command "(Get-CimInstance Win32_VideoController).Name -join \'; \'"')
        hw["wifi"]=_run('powershell -NoProfile -Command "(Get-CimInstance Win32_NetworkAdapter | Where-Object {$_.PhysicalAdapter}).Name -join \'; \'"')
    elif osname=="Linux":
        hw["cpu"]=_run("lscpu | grep 'Model name' | cut -d: -f2").strip()
        hw["gpu"]=_run("lspci | grep -iE 'vga|3d' | head -2")
        hw["wifi"]=_run("lspci | grep -i network | head -2")
    elif osname=="Darwin":
        hw["cpu"]=_run("sysctl -n machdep.cpu.brand_string")
        hw["gpu"]=_run("system_profiler SPDisplaysDataType | grep -i 'chipset model' | head -2")
    return hw
