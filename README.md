# Document Summarization Application

A Python application that uses AWS Bedrock to generate summaries of PDF and TXT documents. The application provides both a web interface (Streamlit) and a command-line interface (CLI) for flexible usage.

## Features

- Support for PDF and TXT file formats
- Web interface for interactive document summarization
- Command-line interface for automation and scripting
- Secure AWS credential management via environment variables
- Powered by AWS Bedrock's Claude 3.7 Sonnet model

## Prerequisites

- Python 3.10 or higher
- AWS account with access to AWS Bedrock
- AWS credentials configured

## Installation

1. Clone or download this repository

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

   If you encounter dependency conflicts, upgrade the conflicting packages:
```bash
pip install --upgrade jinja2 numexpr bottleneck
pip install -r requirements.txt
```

3. Set up your AWS credentials (see Configuration section below)

## Configuration

### Setting up the .env file

The application uses environment variables to manage AWS credentials securely. Create a `.env` file in the project root directory:

1. Copy the example file:
```bash
cp .env.example .env
```

2. Edit the `.env` file and add your AWS credentials:
```
AWS_DEFAULT_REGION=us-east-1
AWS_ACCESS_KEY_ID=your_access_key_here
AWS_SECRET_ACCESS_KEY=your_secret_key_here
AWS_SESSION_TOKEN=your_session_token_here
```

**Note:** The `AWS_SESSION_TOKEN` is optional and only needed if you're using temporary credentials.

### Alternative: Using Default AWS Credential Chain

If you don't create a `.env` file, the application will fall back to the default AWS credential resolution methods:
- Environment variables
- AWS credentials file (`~/.aws/credentials`)
- IAM role (if running on EC2)

## Usage

### Web Interface (Streamlit)

Launch the Streamlit web application:

```bash
streamlit run summarization_app.py
```

This will open a web browser where you can:
1. Upload a PDF or TXT document
2. Enter a prompt describing how you want the document summarized
3. Click "Summarize" to generate the summary

### Command-Line Interface (CLI)

Use the CLI for automation, scripting, or terminal-based workflows:

#### Basic Usage

```bash
python summarization_cli.py --file <path_to_document> --prompt "<your_prompt>"
```

#### Examples

Summarize a PDF file:
```bash
python summarization_cli.py --file report.pdf --prompt "Summarize the key findings and recommendations"
```

Summarize a text file:
```bash
python summarization_cli.py --file notes.txt --prompt "What are the main topics discussed?"
```

Extract specific information:
```bash
python summarization_cli.py --file document.pdf --prompt "List all action items mentioned in the document"
```

#### CLI Options

- `--file` (required): Path to the document file (PDF or TXT format)
- `--prompt` (required): Prompt describing how to summarize the document
- `--help`: Display help information and usage examples

#### Exit Codes

- `0`: Success
- `1`: Error (file not found, unsupported format, or AWS error)

## Supported File Formats

- **PDF** (`.pdf`): Portable Document Format files
- **TXT** (`.txt`): Plain text files

## Error Handling

The application provides clear error messages for common issues:

- **File not found**: Verify the file path is correct
- **Unsupported format**: Ensure the file has a `.pdf` or `.txt` extension
- **AWS errors**: Check your AWS credentials and Bedrock access permissions

## Project Structure

```
.
├── .env                      # AWS credentials (create from .env.example)
├── .env.example              # Template for environment variables
├── config.py                 # AWS configuration management
├── file_processor.py         # File reading and validation
├── summarization_lib.py      # Core summarization logic
├── summarization_app.py      # Streamlit web interface
├── summarization_cli.py      # Command-line interface
├── requirements.txt          # Python dependencies
└── README.md                 # This file
```

## Security Notes

- Never commit your `.env` file to version control
- The `.env` file contains sensitive credentials and should be kept secure
- Use IAM roles when running on AWS infrastructure for better security
- Consider using AWS Secrets Manager for production deployments

## Troubleshooting

### "No module named 'dotenv'"
Install the required dependencies: `pip install -r requirements.txt`

### "Unable to locate credentials"
Ensure your `.env` file is properly configured or that AWS credentials are available through the default credential chain.

### "Access denied" or "Model not found"
Verify that your AWS account has access to AWS Bedrock and the Claude 3.7 Sonnet model in your configured region.

## License

This project is provided as-is for educational and development purposes.
