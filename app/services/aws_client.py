#build aws bedrock clients from .env settings

import boto3
from app.config import settings

def bedrock_runtime_client():
    kwargs = {
        "region_name": settings.aws_region
        }
    if settings.aws_access_key_id and settings.aws_secret_access_key:
        kwargs["aws_access_key_id"] = settings.aws_access_key_id
        kwargs["aws_secret_access_key"] = settings.aws_secret_access_key
        
        if settings.aws_session_token:
            kwargs["aws_session_token"] = settings.aws_session_token
    elif settings.aws_access_key_id or settings.aws_secret_access_key:
   # explain above line: If either the AWS access key ID or secret access key is provided, but not both, raise a ValueError to indicate that both credentials must be provided in the .env file.
        raise ValueError("Both AWS access key ID and secret access key must be provided in .env.") 
    
    return boto3.client("bedrock-runtime", **kwargs)   
    