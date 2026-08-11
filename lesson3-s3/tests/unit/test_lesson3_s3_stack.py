import aws_cdk as core
import aws_cdk.assertions as assertions

from lesson3_s3.lesson3_s3_stack import Lesson3S3Stack

# example tests. To run these tests, uncomment this file along with the example
# resource in lesson3_s3/lesson3_s3_stack.py
def test_sqs_queue_created():
    app = core.App()
    stack = Lesson3S3Stack(app, "lesson3-s3")
    template = assertions.Template.from_stack(stack)

#     template.has_resource_properties("AWS::SQS::Queue", {
#         "VisibilityTimeout": 300
#     })
