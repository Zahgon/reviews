import click
from rich.console import Console

from ..commands import render, render_config
from ..config import GITHUB_TOKEN
from ..errors import InvalidGithubToken
from ..version import __version__

CONTEXT_SETTINGS: dict[str, list[str]] = {"help_option_names": ["-h", "--help"]}


@click.group(context_settings=CONTEXT_SETTINGS)
@click.version_option(__version__, "-v", "--version", message="version %(version)s")
def cli() -> None:
    """Reviews - A terminal UI Dashboard for monitoring code review requests.\n

    For feature requests or bug reports: https://github.com/apoclyps/reviews/issues
    """


@cli.command(help="Show the current configuration used by Reviews")
@click.option("-show", "--show/--hide", default=False, is_flag=True)
def config(show: bool) -> None:
    """
    Command:\n
        reviews config

    Usage:\n
        reviews config --show \n
        reviews config --hide \n
    """
    render_config(show=show)


@cli.command(help="Visualize code review requests as a Dashboard")
@click.option("-p", "--provider", type=str, default="github", show_default="github")
def dashboard(provider: str) -> None:
    """
    Command:\n
        reviews dashboard

    Usage:\n
        reviews dashboard \n
        reviews dashboard --provider=github \n
        reviews dashboard --provider=gitlab \n
    """
    pass


def main() -> None:
    """Entry point to CLI"""
    cli()
