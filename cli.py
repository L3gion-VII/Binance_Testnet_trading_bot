import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box
from bot.validators import validate_order_input
from bot.orders import place_market_order, place_limit_order
from bot.logging_config import setup_logger, log_error

app = typer.Typer(help="Binance Futures Testnet Trading Bot", no_args_is_help=True)
console = Console()
logger = setup_logger()


# ─── Helpers ────────────────────────────────────────────────────────────────

def print_order_summary(label: str, params: dict):
    """Print a summary table of what is about to be placed."""
    table = Table(box=box.SIMPLE, show_header=False)
    table.add_column("Field", style="bold cyan")
    table.add_column("Value", style="white")

    for key, value in params.items():
        table.add_row(key.replace("_", " ").title(), str(value))

    console.print(Panel(table, title=f"[bold yellow]Order Request — {label}[/bold yellow]"))


def print_order_result(response: dict):
    """Print the result returned from Binance."""
    table = Table(box=box.SIMPLE, show_header=False)
    table.add_column("Field", style="bold cyan")
    table.add_column("Value", style="white")

    fields = {
        "Order ID": response.get("order_id"),
        "Symbol": response.get("symbol"),
        "Side": response.get("side"),
        "Type": response.get("type"),
        "Status": response.get("status"),
        "Quantity": response.get("quantity"),
        "Executed Qty": response.get("executed_qty"),
        "Avg Price": response.get("avg_price"),
        "Price": response.get("price"),
        "Stop Price": response.get("stop_price"),
    }

    for key, value in fields.items():
        if value not in (None, ""):
            table.add_row(key, str(value))

    console.print(Panel(table, title="[bold green]Order Response[/bold green]"))


def prompt_common_fields() -> tuple:

    console.print("\n[bold cyan]── Order Details ──[/bold cyan]")

    symbol = typer.prompt("  Symbol (e.g. BTCUSDT)").strip().upper()

    console.print("  Side options: [green]BUY[/green] / [red]SELL[/red]")
    side = typer.prompt("  Side").strip().upper()

    console.print("  Order types: MARKET / LIMIT")
    order_type = typer.prompt("  Order Type").strip().upper()

    quantity = typer.prompt("  Quantity (e.g. 0.01)").strip()

    return symbol, side, order_type, quantity


# ─── Commands ───────────────────────────────────────────────────────────────

@app.command()
def place():
    """Place a new order on Binance Futures Testnet."""

    console.print(Panel(
        "[bold white]Binance Futures Testnet — Trading Bot[/bold white]\n"
        "[dim]All orders are placed on the testnet. No real funds involved.[/dim]",
        style="bold blue"
    ))

    while True:
        symbol, side, order_type, quantity = prompt_common_fields()

        price = None

        if order_type == "LIMIT":
            price = typer.prompt("  Limit Price (e.g. 95000)").strip()

        # ── Validate ──
        try:
            validated = validate_order_input(
                symbol=symbol,
                side=side,
                order_type=order_type,
                quantity=quantity,
                price=price,
            )
        except ValueError as e:
            console.print(f"\n[bold red]Validation Error:[/bold red] {e}")
            again = typer.confirm("\n  Try placing another order?")
            if not again:
                console.print("[yellow]Exiting bot. Goodbye![/yellow]")
                raise typer.Exit()
            continue

        # ── Show summary and confirm ──
        print_order_summary(validated["order_type"], validated)
        confirm = typer.confirm("  Confirm and place this order?")

        if not confirm:
            console.print("[yellow]Order cancelled.[/yellow]")
            again = typer.confirm("\n  Place another order?")
            if not again:
                console.print("[yellow]Exiting bot. Goodbye![/yellow]")
                raise typer.Exit()
            continue

        # ── Place order ──
        console.print("\n[dim]Placing order...[/dim]")

        try:
            if validated["order_type"] == "MARKET":
                response = place_market_order(
                    symbol=validated["symbol"],
                    side=validated["side"],
                    quantity=validated["quantity"],
                )

            elif validated["order_type"] == "LIMIT":
                response = place_limit_order(
                    symbol=validated["symbol"],
                    side=validated["side"],
                    quantity=validated["quantity"],
                    price=validated["price"],
                )

            console.print("\n[bold green]✓ Order placed successfully![/bold green]")
            print_order_result(response)

        except (ConnectionError, TimeoutError) as e:
            log_error(logger, "cli.place", e)
            console.print(f"\n[bold red]Network Error:[/bold red] {e}")

        except RuntimeError as e:
            log_error(logger, "cli.place", e)
            console.print(f"\n[bold red]API Error:[/bold red] {e}")

        except Exception as e:
            log_error(logger, "cli.place", e)
            console.print(f"\n[bold red]Unexpected Error:[/bold red] {e}")

        # ── Continue or exit ──
        console.print("")
        again = typer.confirm("  Place another order?")
        if not again:
            console.print("[yellow]Exiting bot. Goodbye![/yellow]")
            raise typer.Exit()
        console.print("")

@app.command()
def info():
    """Show bot configuration info."""
    from dotenv import load_dotenv
    import os
    load_dotenv()

    api_key = os.getenv("BINANCE_API_KEY", "")
    masked = api_key[:4] + "****" + api_key[-4:] if len(api_key) >= 8 else "NOT SET"

    console.print(Panel(
        f"[bold cyan]Testnet URL:[/bold cyan] https://testnet.binancefuture.com\n"
        f"[bold cyan]API Key:[/bold cyan]     {masked}\n"
        f"[bold cyan]Log File:[/bold cyan]    logs/trading_bot.log",
        title="[bold white]Bot Configuration[/bold white]",
        style="blue"
    ))


def main():
    app()

if __name__ == "__main__":
    main()