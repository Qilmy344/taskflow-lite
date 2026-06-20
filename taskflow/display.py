from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

PRIORITY_LABELS = {1: "[red]🔴 P1[/]", 2: "[yellow]🟡 P2[/]", 3: "[blue]🔵 P3[/]", 4: "[dim]⚪ P4[/]"}

def render_table(tasks):
    table = Table(title="📋 Tasks", show_lines=True)
    table.add_column("ID", style="cyan", width=4)
    table.add_column("Priority", width=8)
    table.add_column("Title", min_width=30)
    table.add_column("Due", style="magenta", width=12)
    for t in tasks:
        table.add_row(
            str(t["id"]),
            PRIORITY_LABELS.get(t["priority"], "?"),
            t["title"],
            t.get("due") or "-",
        )
    console.print(table)

def render_stats(stats):
    panel = Panel(
        f"Total: {stats['total']} | Done: {stats['done']} | Pending: {stats['pending']}\n" +
        "\n".join(f"  {k}: {v}" for k, v in stats["by_priority"].items()),
        title="📊 Statistics",
    )
    console.print(panel)
