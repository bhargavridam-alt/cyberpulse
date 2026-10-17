import os
import sys
import time
import platform
from datetime import datetime
import psutil
from rich.console import Console
from rich.layout import Layout
from rich.live import Live
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich import box

console = Console()


def get_size(bytes_val: float) -> str:
    """Convert raw bytes into human-readable formats (KB, MB, GB, TB)."""
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if bytes_val < 1024.0:
            return f"{bytes_val:.2f} {unit}"
        bytes_val /= 1024.0
    return f"{bytes_val:.2f} PB"


def make_bar(percent: float, width: int = 20) -> Text:
    """Create a color-coded ASCII progress bar based on load percentage."""
    filled = int(width * (percent / 100))
    empty = width - filled
    if percent < 50:
        color = "bright_green"
    elif percent < 80:
        color = "bright_yellow"
    else:
        color = "bright_red"

    bar_str = "█" * filled + "░" * empty
    return Text(f"[{bar_str}] {percent:>5.1f}%", style=color)


def build_header() -> Panel:
    """Generate the top system banner."""
    uname = platform.uname()
    boot_time = datetime.fromtimestamp(psutil.boot_time()).strftime("%Y-%m-%d %H:%M:%S")
    now = datetime.now().strftime("%H:%M:%S")

    grid = Table.grid(expand=True)
    grid.add_column(justify="left", ratio=1)
    grid.add_column(justify="center", ratio=1)
    grid.add_column(justify="right", ratio=1)

    grid.add_row(
        f"[bold cyan]⚡ CYBERPULSE TELEMETRY[/bold cyan] | [white]{uname.system} {uname.release}[/white]",
        f"[bold magenta]Host:[/bold magenta] {uname.node}",
        f"[bold green]Boot:[/bold green] {boot_time} | [bold yellow]Time:[/bold yellow] {now}",
    )
    return Panel(grid, style="cyan", box=box.HEAVY)


def build_cpu_panel() -> Panel:
    """Generate the per-core CPU telemetry table."""
    cpu_percents = psutil.cpu_percent(percpu=True)
    total_cpu = psutil.cpu_percent()
    freq = psutil.cpu_freq()
    freq_str = f"{freq.current:.0f} MHz" if freq else "N/A"

    table = Table(box=box.SIMPLE_HEAVY, expand=True, show_header=True, header_style="bold cyan")
    table.add_column("Core", style="bold white", width=8)
    table.add_column("Load", justify="left")

    table.add_row("[bold magenta]TOTAL[/bold magenta]", make_bar(total_cpu, 24))
    for i, pct in enumerate(cpu_percents[:8]):
        table.add_row(f"Core {i}", make_bar(pct, 24))

    return Panel(
        table,
        title=f"[bold cyan]CPU Load ({freq_str})[/bold cyan]",
        border_style="bright_blue",
        box=box.ROUNDED,
    )


def build_memory_network_panel() -> Panel:
    """Generate RAM, Swap, Disk, and Network I/O statistics."""
    mem = psutil.virtual_memory()
    swap = psutil.swap_memory()
    root_path = os.path.abspath(os.sep)
    disk = psutil.disk_usage(root_path)
    net = psutil.net_io_counters()

    table = Table(box=box.SIMPLE_HEAVY, expand=True, show_header=True, header_style="bold magenta")
    table.add_column("Metric", style="bold white", width=12)
    table.add_column("Usage", justify="left")
    table.add_column("Details", justify="right", style="cyan")

    table.add_row(
        "RAM",
        make_bar(mem.percent, 18),
        f"{get_size(mem.used)} / {get_size(mem.total)}",
    )
    table.add_row(
        "Swap",
        make_bar(swap.percent, 18),
        f"{get_size(swap.used)} / {get_size(swap.total)}",
    )
    table.add_row(
        "Disk",
        make_bar(disk.percent, 18),
        f"{get_size(disk.used)} / {get_size(disk.total)}",
    )
    table.add_row(
        "Net Sent",
        Text("▲ UPLINK", style="bold green"),
        get_size(net.bytes_sent),
    )
    table.add_row(
        "Net Recv",
        Text("▼ DOWNLINK", style="bold yellow"),
        get_size(net.bytes_recv),
    )

    return Panel(
        table,
        title="[bold magenta]Memory, Storage & Network[/bold magenta]",
        border_style="magenta",
        box=box.ROUNDED,
    )


def build_processes_panel() -> Panel:
    """Fetch and rank the top active processes by memory consumption."""
    table = Table(box=box.SIMPLE, expand=True, header_style="bold green")
    table.add_column("PID", style="cyan", width=8)
    table.add_column("Process Name", style="bold white")
    table.add_column("CPU %", justify="right", style="yellow", width=10)
    table.add_column("MEM %", justify="right", style="magenta", width=10)

    procs = []
    for p in psutil.process_iter(["pid", "name", "cpu_percent", "memory_percent"]):
        try:
            procs.append(p.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    top_procs = sorted(procs, key=lambda x: x.get("memory_percent") or 0.0, reverse=True)[:6]

    for proc in top_procs:
        table.add_row(
            str(proc["pid"]),
            (proc["name"] or "Unknown")[:28],
            f"{(proc['cpu_percent'] or 0.0):.1f}%",
            f"{(proc['memory_percent'] or 0.0):.1f}%",
        )

    return Panel(
        table,
        title="[bold green]Top Active Processes (Press Ctrl+C to Exit)[/bold green]",
        border_style="green",
        box=box.ROUNDED,
    )


def generate_dashboard() -> Layout:
    """Assemble the complete terminal layout."""
    layout = Layout()
    layout.split_column(
        Layout(name="header", size=3),
        Layout(name="middle", ratio=1),
        Layout(name="footer", size=11),
    )
    layout["middle"].split_row(
        Layout(name="cpu"),
        Layout(name="mem_net"),
    )

    layout["header"].update(build_header())
    layout["cpu"].update(build_cpu_panel())
    layout["mem_net"].update(build_memory_network_panel())
    layout["footer"].update(build_processes_panel())
    return layout


def main():
    if "--test" in sys.argv:
        console.print(generate_dashboard())
        console.print("[bold green]✔ CyberPulse self-test passed.[/bold green]")
        return

    console.clear()
    try:
        with Live(generate_dashboard(), refresh_per_second=2, screen=True) as live:
            while True:
                time.sleep(0.5)
                live.update(generate_dashboard())
    except KeyboardInterrupt:
        console.clear()
        console.print("[bold cyan]⚡ CyberPulse terminated cleanly.[/bold cyan]")


if __name__ == "__main__":
    main()
