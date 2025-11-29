import boto3
import config
import re


def sanitize_document_name(doc_name: str) -> str:
    """
    Sanitizes document name to meet AWS Bedrock requirements.

    AWS Bedrock document names can only contain:
    - Alphanumeric characters
    - Whitespace characters (single consecutive only)
    - Hyphens, parentheses, and square brackets

    Args:
        doc_name: Original document name (may include file extension)

    Returns:
        str: Sanitized document name without extension
    """
    # Remove file extension (e.g., .pdf, .txt)
    import os

    name_without_ext = os.path.splitext(doc_name)[0]

    # Replace multiple consecutive whitespace with single space
    sanitized = re.sub(r"\s+", " ", name_without_ext)

    # Remove any characters that aren't alphanumeric, whitespace, hyphens, parentheses, or square brackets
    # Note: \w includes underscore, so we use a-zA-Z0-9 explicitly
    sanitized = re.sub(r"[^a-zA-Z0-9\s\-\(\)\[\]]", "", sanitized)

    # Trim whitespace
    sanitized = sanitized.strip()

    # If empty after sanitization, use default
    if not sanitized:
        sanitized = "Document"

    return sanitized


def get_summary(
    doc_content: bytes, doc_format: str, prompt: str, doc_name: str = "Document"
) -> str:
    """
    Generates a summary of a document using AWS Bedrock.

    Args:
        doc_content: Document content as bytes
        doc_format: Document format ('pdf' or 'txt')
        prompt: User prompt for summarization
        doc_name: Optional name for the document (default: "Document")

    Returns:
        str: Generated summary text
    """
    # Sanitize document name to meet AWS Bedrock requirements
    sanitized_name = sanitize_document_name(doc_name)

    # Build document message structure
    doc_message = {
        "role": "user",
        "content": [
            {
                "document": {
                    "name": sanitized_name,
                    "format": doc_format,
                    "source": {"bytes": doc_content},
                }
            },
            {"text": prompt},
        ],
    }

    # Load AWS configuration from environment
    aws_config = config.load_aws_config()

    # Create boto3 session with credentials from config
    session = boto3.Session(
        region_name=aws_config["region"],
        aws_access_key_id=aws_config["aws_access_key_id"],
        aws_secret_access_key=aws_config["aws_secret_access_key"],
        aws_session_token=aws_config["aws_session_token"],
    )

    bedrock = session.client(service_name="bedrock-runtime")

    response = bedrock.converse(
        modelId="us.anthropic.claude-3-7-sonnet-20250219-v1:0",
        messages=[doc_message],
        inferenceConfig={"maxTokens": 2000, "temperature": 0},
    )

    return response["output"]["message"]["content"][0]["text"]
