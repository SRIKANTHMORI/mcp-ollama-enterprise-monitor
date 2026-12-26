
import json
import platform
import shutil

from mcp.server import MCPServer

# Create our MCP server
mcp = MCPServer("Enterprise System Monitor")


@mcp.tool()
def get_system_info() -> str:
    """Get operating system, hostname and kernel information."""

    info = {
        "hostname": platform.node(),
        "operating_system": platform.system(),
        "platform": platform.platform(),
        "architecture": platform.machine(),
        "kernel": platform.release()
    }

    return json.dumps(info, indent=2)


@mcp.tool()
def get_memory_info() -> str:
    """Get total, used and available RAM and swap memory in MB."""

    memory = {}

    with open("/proc/meminfo", "r", encoding="utf-8") as file:
        for line in file:
            key, value = line.split(":", 1)
            memory[key] = int(value.strip().split()[0])

    total = memory["MemTotal"]
    available = memory["MemAvailable"]
    swap_total = memory["SwapTotal"]
    swap_free = memory["SwapFree"]

    result = {
        "total_ram_mb": round(total / 1024, 2),
        "used_ram_mb": round((total - available) / 1024, 2),
        "available_ram_mb": round(available / 1024, 2),
        "total_swap_mb": round(swap_total / 1024, 2),
        "used_swap_mb": round((swap_total - swap_free) / 1024, 2)
    }

    return json.dumps(result, indent=2)


@mcp.tool()
def get_disk_info() -> str:
    """Get total, used and available disk space for the Linux root filesystem."""

    usage = shutil.disk_usage("/")

    result = {
        "total_gb": round(usage.total / (1024 ** 3), 2),
        "used_gb": round(usage.used / (1024 ** 3), 2),
        "available_gb": round(usage.free / (1024 ** 3), 2),
        "usage_percent": round((usage.used / usage.total) * 100, 2)
    }

    return json.dumps(result, indent=2)


if __name__ == "__main__":
    mcp.run()
