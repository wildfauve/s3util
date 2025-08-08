# put_url = s3.generate_presigned_url('put_object',
#                                     {"Bucket": bucket, "Key": "test1.csv"},
#                                     ExpiresIn=3600)
#
# # print(f"curl -v -X PUT -H 'Content-Type: text/csv' -T test1.csv '{put_url}'")
# print(f'curl -v -X PUT -T "test1.csv" "{put_url}"')
import boto3


def _client():
    return boto3.client('s3', config=S3_CONFIG)
