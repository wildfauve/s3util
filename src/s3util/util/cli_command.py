import subprocess
from typing import Any

import click
import pendulum
from returns.result import Result, Success, Failure

CLI_NAME = 's3'


def echo(msg: Any, ctx: dict = None):
    formatted_time = pendulum.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
    if ctx:
        click.echo(f"[{CLI_NAME}][{formatted_time}] {msg} {ctx}")
        return None
    click.echo(f"[{CLI_NAME}][{formatted_time}] {msg}")


def new_line_splitter(res):
    return decode(res).split('\n')


def decode(by):
    return by.decode('utf-8')


def run_command(cmd: list,
                message: str = "",
                return_result: bool = False,
                result_parser: callable = new_line_splitter,
                echo_cli_cmd: bool = True) -> Result:
    if echo_cli_cmd:
        echo("\n")
        echo(" ".join(cmd))

    pipe = subprocess.Popen(" ".join(cmd), shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    result = pipe.communicate()

    if pipe.returncode == 0:
        echo("SUCCESS: {}".format(message))
        return result_returner(result, return_result, result_parser)

    echo("FAILURE: {}".format(message))
    echo("FAILURE: {}".format(result[0].decode()))
    return Failure(f"Failure executing command: {" ".join(cmd)} \n{decode(result[0])}")


def result_returner(result, return_result, result_parser):
    if not return_result:
        return Success(None)
    res, status = result
    return Success(result_parser(res))
