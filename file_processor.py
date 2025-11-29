"""
File processing module for document summarization.
Handles reading and validating PDF and TXT files.
"""

import os


def get_file_format(file_path: str) -> str:
    """
    Extracts and validates file extension from file path.
    
    Args:
        file_path: Path to the file
        
    Returns:
        str: File format ('pdf' or 'txt')
        
    Raises:
        ValueError: If file extension is not .pdf or .txt
    """
    # Extract extension and convert to lowercase
    _, ext = os.path.splitext(file_path)
    ext = ext.lower()
    
    # Validate extension
    if ext == '.pdf':
        return 'pdf'
    elif ext == '.txt':
        return 'txt'
    else:
        raise ValueError(f"Unsupported file format: {ext}. Only .pdf and .txt files are supported.")


def read_document(file_path: str) -> tuple[bytes, str]:
    """
    Reads a document file and returns its content and format.
    
    Args:
        file_path: Path to the document file
        
    Returns:
        tuple: (content as bytes, format as string)
        
    Raises:
        FileNotFoundError: If the file does not exist
        ValueError: If the file format is not supported
    """
    # Validate file existence
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    
    # Get and validate file format
    file_format = get_file_format(file_path)
    
    # Read file content as bytes
    with open(file_path, 'rb') as f:
        content = f.read()
    
    return (content, file_format)
