"""
Command-line interface for document summarization.
Allows users to summarize PDF and TXT files from the terminal.
"""

import argparse
import sys
import file_processor
import summarization_lib


def main():
    """
    CLI entry point for document summarization.
    Parses command-line arguments and orchestrates the summarization process.
    """
    # Create argument parser
    parser = argparse.ArgumentParser(
        description='Summarize PDF and TXT documents using AWS Bedrock',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python summarization_cli.py --file document.pdf --prompt "Summarize the key points"
  python summarization_cli.py --file report.txt --prompt "What are the main findings?"
        """
    )
    
    # Define required arguments
    parser.add_argument(
        '--file',
        required=True,
        help='Path to the document file (PDF or TXT format)'
    )
    
    parser.add_argument(
        '--prompt',
        required=True,
        help='Prompt describing how to summarize the document'
    )
    
    # Parse arguments
    args = parser.parse_args()
    
    try:
        # Read document using file processor
        doc_content, doc_format = file_processor.read_document(args.file)
        
        # Generate summary using summarization library
        summary = summarization_lib.get_summary(
            doc_content=doc_content,
            doc_format=doc_format,
            prompt=args.prompt,
            doc_name=args.file
        )
        
        # Output summary to stdout
        print(summary)
        sys.exit(0)
        
    except FileNotFoundError as e:
        # Handle missing file error
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
        
    except ValueError as e:
        # Handle invalid file format error
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
        
    except Exception as e:
        # Handle any other errors
        print(f"Error: An unexpected error occurred: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
