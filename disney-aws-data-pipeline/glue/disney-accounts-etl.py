import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
import gs_flatten
from awsgluedq.transforms import EvaluateDataQuality
import re

args = getResolvedOptions(sys.argv, ['JOB_NAME'])
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# Default ruleset used by all target nodes with data quality enabled
DEFAULT_DATA_QUALITY_RULESET = """
    Rules = [
        ColumnCount > 0
    ]
"""

# Script generated for node Amazon S3
AmazonS3_node1795036644689 = glueContext.create_dynamic_frame.from_options(format_options={"multiLine": "false"}, connection_type="s3", format="json", connection_options={"paths": ["s3://disney-projekt-aws-damian-alicja/AWSDynamoDB/01795033979997-9c57ded7/data/"], "recurse": True}, transformation_ctx="AmazonS3_node1795036644689")

# Script generated for node Flatten
Flatten_node1795037005221 = AmazonS3_node1795036644689.gs_flatten()

# Script generated for node Filter
Filter_node1795037013485 = Filter.apply(frame=Flatten_node1795037005221, f=lambda row: (bool(re.match("ACTIVE", row["Item.Status.S"]))), transformation_ctx="Filter_node1795037013485")

# Script generated for node Amazon S3
EvaluateDataQuality().process_rows(frame=Filter_node1795037013485, ruleset=DEFAULT_DATA_QUALITY_RULESET, publishing_options={"dataQualityEvaluationContext": "EvaluateDataQuality_node1795036250265", "enableDataQualityResultsPublishing": True}, additional_options={"dataQualityResultsPublishing.strategy": "BEST_EFFORT", "observations.scope": "ALL"})
AmazonS3_node1795037515261 = glueContext.write_dynamic_frame.from_options(frame=Filter_node1795037013485, connection_type="s3", format="glueparquet", connection_options={"path": "s3://disney-projekt-aws-damian-alicja/etl-output/accounts_active/", "partitionKeys": []}, format_options={"compression": "snappy"}, transformation_ctx="AmazonS3_node1795037515261")

job.commit()