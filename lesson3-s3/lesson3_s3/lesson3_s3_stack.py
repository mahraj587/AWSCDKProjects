from aws_cdk import (
    # Duration,
    Stack,
    Tags,
    aws_s3 as s3,
    RemovalPolicy,
    CfnOutput
    # aws_sqs as sqs,
)

from constructs import Construct

class Lesson3S3Stack(Stack):

    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # The code that defines your stack goes here
        bucket = s3.Bucket(self, "MyFirstBucket", versioned=True, removal_policy=RemovalPolicy.DESTROY, encryption=s3.BucketEncryption.S3_MANAGED, auto_delete_objects=True, bucket_name="my-first-bucket-1234567890")
        Tags.of(bucket).add("Environment", "Dev")
        CfnOutput(self, "BucketName", value=bucket.bucket_name, description="The name of the S3 bucket")
        # example resource
        # queue = sqs.Queue(
        #     self, "Lesson3S3Queue",
        #     visibility_timeout=Duration.seconds(300),
        # )
