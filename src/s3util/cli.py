import logging

import click

from . import (s3_commands)
from .util import logger


@click.group()
def cli():
    logger.LogConfig(logger=logger.RichConsoleLogger(level=logging.INFO), level=logging.INFO)
    pass


cli.add_command(s3_commands.post)
