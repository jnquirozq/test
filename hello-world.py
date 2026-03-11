from rich.console import Console
from rich.panel import Panel
from rich.text import Text

console = Console()

# Crear un panel con estilo
panel = Panel(
    Text("Hello, Adamatics!", justify="center", style="bold magenta"),
    title="[bold cyan]Welcome",
    subtitle="See you soon!",
    expand=False,
    padding=(1, 3)
)

console.print(panel)