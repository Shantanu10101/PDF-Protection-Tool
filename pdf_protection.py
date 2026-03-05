#!/usr/bin/env python3
"""
PDF Protection Tool
Adds password encryption to an existing PDF file.

Usage:
    python pdf_protection.py <input_pdf> <output_pdf> <password>
"""

import sys
import PyPDF2
from pathlib import Path


def create_password_protected_pdf(input_pdf, output_pdf, password):
    """
    Creates a password-protected copy of a PDF file.
    
    Args:
        input_pdf (str): Path to the input PDF file
        output_pdf (str): Path for the output encrypted PDF file
        password (str): Password to protect the PDF
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        # Open the input PDF in binary read mode
        with open(input_pdf, 'rb') as pdf_file:
            # Create a PDF reader object
            pdf_reader = PyPDF2.PdfReader(pdf_file)
            
            # Create a PDF writer object
            pdf_writer = PyPDF2.PdfWriter()
            
            # Get the number of pages
            num_pages = len(pdf_reader.pages)
            print(f"Processing {num_pages} pages...")
            
            # Copy all pages to the writer
            for page_num in range(num_pages):
                page = pdf_reader.pages[page_num]
                pdf_writer.add_page(page)
                print(f"  Added page {page_num + 1}/{num_pages}")
            
            # Encrypt the PDF with the password
            pdf_writer.encrypt(password)
            print(f"Encrypting with password...")
            
            # Write the encrypted PDF to the output file
            with open(output_pdf, 'wb') as output_file:
                pdf_writer.write(output_file)
        
        print(f"\n✓ Success! Password-protected PDF created: {output_pdf}")
        print(f"✓ Password: {password}")
        return True
        
    except FileNotFoundError:
        print(f"\n✗ Error: Input file '{input_pdf}' not found!")
        print("Please check the file path and try again.")
        return False
        
    except PyPDF2.errors.PdfReadError as e:
        print(f"\n✗ Error: Invalid or corrupted PDF file!")
        print(f"Details: {e}")
        return False
        
    except PermissionError:
        print(f"\n✗ Error: Permission denied!")
        print(f"Cannot write to '{output_pdf}'. Check file permissions.")
        return False
        
    except Exception as e:
        print(f"\n✗ Unexpected error occurred!")
        print(f"Details: {e}")
        return False


def main():
    """
    Main function to handle command-line arguments and execute PDF protection.
    """
    print("=" * 60)
    print("PDF Protection Tool")
    print("=" * 60)
    
    # Check if correct number of arguments provided
    if len(sys.argv) != 4:
        print("\n✗ Error: Incorrect number of arguments!")
        print("\nUsage:")
        print("  python pdf_protection.py <input_pdf> <output_pdf> <password>")
        print("\nExample:")
        print("  python pdf_protection.py document.pdf secure_document.pdf MyP@ssw0rd")
        print("\nArguments:")
        print("  input_pdf   - Path to the PDF file you want to protect")
        print("  output_pdf  - Path where the protected PDF will be saved")
        print("  password    - Password to encrypt the PDF")
        print("=" * 60)
        sys.exit(1)
    
    # Extract command-line arguments
    input_pdf = sys.argv[1]
    output_pdf = sys.argv[2]
    password = sys.argv[3]
    
    # Display configuration
    print(f"\nInput PDF:  {input_pdf}")
    print(f"Output PDF: {output_pdf}")
    print(f"Password:   {'*' * len(password)} (hidden)")
    print("\n" + "-" * 60)
    
    # Check if input file exists
    if not Path(input_pdf).exists():
        print(f"\n✗ Error: Input file '{input_pdf}' does not exist!")
        sys.exit(1)
    
    # Check if output file already exists
    if Path(output_pdf).exists():
        response = input(f"\n⚠ Warning: '{output_pdf}' already exists. Overwrite? (y/n): ")
        if response.lower() != 'y':
            print("Operation cancelled.")
            sys.exit(0)
    
    # Create the password-protected PDF
    print("\nProcessing...\n")
    success = create_password_protected_pdf(input_pdf, output_pdf, password)
    
    print("=" * 60)
    
    if success:
        print("\n🎉 PDF successfully protected!")
        print(f"\nYou can now test cracking it with:")
        print(f"  python pdf_cracker.py {output_pdf} --wordlist sample_wordlist.txt")
    else:
        print("\n❌ Failed to protect PDF. Please check the errors above.")
        sys.exit(1)


if __name__ == "__main__":
    main()
