# 🔐 PDF Protection Tool

A Python-based command-line tool for adding password encryption to PDF files.

 📋 Description

This tool provides a simple and effective way to protect PDF files with password encryption. Built using Python and the PyPDF2 library, it allows users to secure sensitive documents through a command-line interface.

 ✨ Features

- 🔒 Password protection for PDF files
- 💻 Easy-to-use command-line interface
- ⚡ Fast and efficient encryption
- 🛡️ Robust error handling
- 📄 Support for all PDF types

 🚀 Installation

 Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

 Install Dependencies

```bash
pip install PyPDF2
```

 📖 Usage

 Basic Syntax

```bash
python pdf_protection.py <input_pdf> <output_pdf> <password>
```

 Example

```bash
python pdf_protection.py document.pdf protected_document.pdf MySecurePass123
```

 Arguments

| Argument | Description | Example |
|----------|-------------|---------|
| `input_pdf` | Path to the PDF file you want to protect | `report.pdf` |
| `output_pdf` | Path where the protected PDF will be saved | `secure_report.pdf` |
| `password` | Password to encrypt the PDF | `MyPassword123!` |

 💡 Examples

Protect a report:
```bash
python pdf_protection.py annual_report.pdf protected_report.pdf CompanySecret2024
```

Protect a personal document:
```bash
python pdf_protection.py tax_return.pdf secure_taxes.pdf MyTaxPass!
```

Protect with complex password:
```bash
python pdf_protection.py confidential.pdf locked.pdf "MyC0mpl3x!P@ssw0rd"
```

 🔍 How It Works

1. Read Input PDF - Opens and reads the original PDF file
2. Copy Content - Copies all pages from the original PDF
3. Apply Encryption - Adds password protection using PyPDF2's encryption
4. Save Protected PDF - Writes the encrypted PDF to the output file

 🛡️ Security Notes

- Use strong passwords: Combine uppercase, lowercase, numbers, and special characters
- Keep passwords safe: Store passwords securely (password manager recommended)
- Test before deleting: Always verify the protected PDF works before deleting the original
- No password recovery: If you forget the password, the PDF cannot be recovered

 ⚠️ Error Handling

The tool handles common errors gracefully:

- ❌ File not found: Validates input file exists
- ❌ Invalid PDF: Checks if the file is a valid PDF
- ❌ Permission denied: Handles file permission issues
- ❌ Incorrect arguments: Provides usage instructions

 📸 Screenshots

 Running the Tool
```
$ python pdf_protection.py report.pdf protected.pdf mypass123
Successfully encrypted 'report.pdf' and saved as 'protected.pdf'
```

 Password Prompt
When opening the protected PDF, users will see a password prompt.

 🎓 Learning Outcomes

This project demonstrates:

- ✅ File I/O operations in Python
- ✅ Working with binary files
- ✅ PDF manipulation using PyPDF2
- ✅ Command-line argument parsing
- ✅ Exception handling and error management
- ✅ Security best practices

 🔧 Technical Details

 Dependencies
- PyPDF2: PDF manipulation and encryption

 Python Version
- Python 3.7+

File Structure
```
pdf-protection-tool/
├── pdf_protection.py    # Main script
├── README.md           # Documentation
├── requirements.txt    # Dependencies
└── examples/          # Sample PDFs (optional)
```

🤝 Contributing

Contributions are welcome! Feel free to:

- Report bugs
- Suggest new features
- Submit pull requests

📝 License

This project is created for educational purposes as part of the Inlighn Tech Cybersecurity Internship.

 👤 Author

  [Shantanu]
- Internship: Offensive Cybersecurity Intern @ Inlighn Tech
- Email: [Your Email]
- LinkedIn: [Your LinkedIn]

 🙏 Acknowledgments

- Inlighn Tech for the internship opportunity
- PyPDF2 library developers
- Python community


