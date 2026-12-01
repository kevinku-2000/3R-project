"""Command-line interface for greetings and Excel statistics."""

import click
import pandas as pd

from three_r_project.analysis import hello_world, summarize_data


@click.command()
@click.option("--message", help="Type a message to say.")
@click.option(
    "--input",
    "input_file",
    type=click.Path(exists=True, dir_okay=False),
    help="Excel file without a header; analyze the first column.",
)
@click.version_option()
def three_r_project_cli(message, input_file):
    """Display a greeting or calculate statistics from an Excel file."""
    if input_file is not None:
        if message is not None:
            raise click.UsageError("請勿同時使用 --message 和 --input")

        try:
            frame = pd.read_excel(input_file, header=None, engine="openpyxl")
            result = summarize_data(frame.iloc[:, 0].tolist())
        except (ValueError, TypeError, OSError, IndexError) as exc:
            raise click.ClickException(str(exc)) from exc

        click.echo(f"mean: {result['mean']:.6f}")
        click.echo(f"variance: {result['variance']:.6f}")
    else:
        if message is None:
            message = click.prompt("message")
        click.echo(hello_world(message))
