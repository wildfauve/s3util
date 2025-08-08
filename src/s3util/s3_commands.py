from pathlib import Path

import click

from . import cli_helpers
from .domain import form_post


@click.group(name='post', help="Ariel sub-commands")
def post():
    pass


@post.command()
@click.option("--bucket", '-b', required=True,
              help='S3 Bucket')
@click.option("--s3-path", '-p', required=True,
              help='S3 Key')
@click.option("--file-path", '-f', required=True, multiple=True,
              help='Path of the file to upload')
def form(bucket, s3_path, file_path: tuple[str]):
    """
    Posts a file to s3
    e.g.
    """
    cli_helpers.and_finally(form_post.upload(bucket,
                                             s3_path,
                                             [Path(p) for p in file_path]))
