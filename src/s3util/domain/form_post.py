from pathlib import Path

import boto3
from botocore.config import Config
from returns.pipeline import is_successful
from returns.result import Success

from s3util.util import cli_command, logger

S3_CONFIG = Config(signature_version='s3v4', region_name='ap-southeast-2')


def upload(bucket_name: str, s3_path: str, upload_files: list[Path]):
    post = _generate_post(bucket_name=bucket_name,
                          s3_path=s3_path)

    for file in upload_files:
        post_form = (" ".join(f"-F {k}='{v}' " for (k, v) in post["fields"].items()))
        cmds = ["curl -v -X POST",
                post_form,
                f'-F file="@{str(file)}"',
                post["url"]]
        result = cli_command.run_command(cmds, return_result=True)

        if is_successful(result):
            logger.info(f"POST Action Result: \n{'\n'.join(result.unwrap())}")
        else:
            breakpoint()

    return Success(None)


def _generate_post(bucket_name: str, s3_path: str):
    return _client().generate_presigned_post(Bucket=bucket_name,
                                             Key=s3_path + "/${filename}",
                                             ExpiresIn=3600)


def _client():
    return boto3.client('s3', config=S3_CONFIG)

# multi_file_post = s3.generate_presigned_post(Bucket=bucket,
#                                              Key="tenant1",
#                                              Conditions=[["starts-with", "$key", "x"]])
