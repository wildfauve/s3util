from pathlib import Path

from returns.pipeline import is_successful
from returns.result import Failure, Result, Success, safe

from s3util.util import logger

hl = "[bold magenta]"
end_hl = "[/bold magenta]"


def and_finally(result):
    if is_successful(result):
        logger.info("Success!")
    else:
        logger.error(f"[red]Failure! {_failure_msg(result)}")



def _failure_msg(result: Result):
    err = result.failure()
    if isinstance(err, str):
        return err
    if isinstance(err, Exception):
        return str(err)
    return "Unknown error"