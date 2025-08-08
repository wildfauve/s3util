import io

import click
from rich import print
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.pretty import Pretty
from rich.prompt import Prompt
from rich.table import Table
from rich.tree import Tree

green = "[green]"
blue = "[blue]"
hl = "[bold magenta]"
end_hl = "[/bold magenta]"

cons = Console()


def pretty(obj):
    return Pretty(obj)

def print(body: str):
    cons.print(body)

def print_and_wait(body: str):
    cons.print(body)
    answer = click.prompt("(c)ontinue", 'c', type=click.Choice(['c']))
    return answer


def print_and_wait_or_stop(body: str):
    cons.print(body)
    answer = click.prompt("(c)ontinue  (s)top", 'c', type=click.Choice(['c', 's']))
    return answer


def terminal_console():
    return Console()


def tree(name):
    return Tree(name)


def table(title):
    return Table(title=title)


def md(markdown: str):
    return Markdown(markdown)


def to_string_console():
    return Console(file=io.StringIO(), width=120)


def panel(body):
    return cons.print(Panel.fit(body))


def console_print(obj):
    print(obj)


def prompt(text, default_choice, valid_choices):
    return Prompt.ask(text, choices=valid_choices, default=default_choice)
    # return click.prompt(text, default_choice, type=click.Choice(valid_choices))
