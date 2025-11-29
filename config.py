"""
Configuration management module for AWS credentials.
Loads AWS configuration from .env file using python-dotenv.
"""

import os
from dotenv import load_dotenv


def load_aws_config() -> dict:
    """
    Loads AWS configuration from .env file.
    
    Returns:
        dict: Dictionary containing AWS configuration with keys:
            - region: AWS region (or None)
            - aws_access_key_id: AWS access key ID (or None)
            - aws_secret_access_key: AWS secret access key (or None)
            - aws_session_token: AWS session token (or None)
    
    If .env file doesn't exist, returns None values to allow boto3
    to fall back to default AWS credential chain.
    """
    # Load .env file if it exists (doesn't raise error if missing)
    load_dotenv()
    
    # Read AWS configuration from environment variables
    # Returns None if not set, allowing boto3 default credential chain
    config = {
        "region": os.getenv("AWS_DEFAULT_REGION"),
        "aws_access_key_id": os.getenv("AWS_ACCESS_KEY_ID"),
        "aws_secret_access_key": os.getenv("AWS_SECRET_ACCESS_KEY"),
        "aws_session_token": os.getenv("AWS_SESSION_TOKEN")
    }
    
    return config
