"""
Unit tests for file_processor module.
"""

import unittest
import os
import tempfile
from file_processor import get_file_format, read_document


class TestGetFileFormat(unittest.TestCase):
    """Tests for get_file_format function."""
    
    def test_pdf_extension(self):
        """Test that .pdf extension returns 'pdf'."""
        result = get_file_format("document.pdf")
        self.assertEqual(result, "pdf")
    
    def test_txt_extension(self):
        """Test that .txt extension returns 'txt'."""
        result = get_file_format("document.txt")
        self.assertEqual(result, "txt")
    
    def test_uppercase_extension(self):
        """Test that uppercase extensions are handled correctly."""
        self.assertEqual(get_file_format("document.PDF"), "pdf")
        self.assertEqual(get_file_format("document.TXT"), "txt")
    
    def test_unsupported_extension(self):
        """Test that unsupported extensions raise ValueError."""
        with self.assertRaises(ValueError) as context:
            get_file_format("document.docx")
        self.assertIn("Unsupported file format", str(context.exception))
    
    def test_no_extension(self):
        """Test that files without extension raise ValueError."""
        with self.assertRaises(ValueError):
            get_file_format("document")


class TestReadDocument(unittest.TestCase):
    """Tests for read_document function."""
    
    def setUp(self):
        """Create temporary test files."""
        # Create temporary PDF file
        self.pdf_file = tempfile.NamedTemporaryFile(mode='wb', suffix='.pdf', delete=False)
        self.pdf_file.write(b'PDF content')
        self.pdf_file.close()
        
        # Create temporary TXT file
        self.txt_file = tempfile.NamedTemporaryFile(mode='wb', suffix='.txt', delete=False)
        self.txt_file.write(b'Text content')
        self.txt_file.close()
    
    def tearDown(self):
        """Clean up temporary files."""
        os.unlink(self.pdf_file.name)
        os.unlink(self.txt_file.name)
    
    def test_read_pdf_file(self):
        """Test reading a valid PDF file."""
        content, file_format = read_document(self.pdf_file.name)
        self.assertEqual(content, b'PDF content')
        self.assertEqual(file_format, 'pdf')
    
    def test_read_txt_file(self):
        """Test reading a valid TXT file."""
        content, file_format = read_document(self.txt_file.name)
        self.assertEqual(content, b'Text content')
        self.assertEqual(file_format, 'txt')
    
    def test_file_not_found(self):
        """Test that missing file raises FileNotFoundError."""
        with self.assertRaises(FileNotFoundError) as context:
            read_document("nonexistent_file.pdf")
        self.assertIn("File not found", str(context.exception))
    
    def test_unsupported_format(self):
        """Test that unsupported file format raises ValueError."""
        # Create temporary file with unsupported extension
        unsupported_file = tempfile.NamedTemporaryFile(mode='wb', suffix='.docx', delete=False)
        unsupported_file.write(b'content')
        unsupported_file.close()
        
        try:
            with self.assertRaises(ValueError) as context:
                read_document(unsupported_file.name)
            self.assertIn("Unsupported file format", str(context.exception))
        finally:
            os.unlink(unsupported_file.name)


if __name__ == '__main__':
    unittest.main()
