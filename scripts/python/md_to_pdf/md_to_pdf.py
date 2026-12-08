import argparse
import re
from pathlib import Path
from markdown_pdf import MarkdownPdf, Section

__version__ = "1.0.0"

def convert_task_lists_to_radio_dots(markdown_content):
    """
    Automatically converts Markdown task lists:
    - [x] or - [X] -> - ● (Filled radio bubble)
    - [ ]          -> - ○ (Empty radio bubble)
    """
    # Replace checked items (- [x]) with a filled dot
    content = re.sub(r'^\s*[-*]\s*\[[xX]\]\s*', '- ● ', markdown_content, flags=re.MULTILINE)
    # Replace unchecked items (- [ ]) with an empty circle
    content = re.sub(r'^\s*[-*]\s*\[\s*\]\s*', '- ○ ', content, flags=re.MULTILINE)
    return content

def main():
    parser = argparse.ArgumentParser(description="Convert Markdown to PDF with radio-bubble quiz formatting.")
    parser.add_argument("--input", "-i", type=str, help="Path to the input Markdown (.md) file.")
    parser.add_argument("--output", "-o", type=str, default="output.pdf", help="Path to the output PDF file.")
    
    # Custom CSS to make the radio bubbles look crisp and aligned
    default_css = """
    ul {
        list-style-type: none;
        padding-left: 10px;
    }
    li {
        margin-bottom: 6px;
    }
    """
    parser.add_argument("--css", type=str, default=default_css, help="Custom CSS string.")
    
    args = parser.parse_args()
    
    input_file = args.input
    if not input_file:
        input_file = input("Please enter the input Markdown filename (e.g., quiz.md): ").strip()
        
    input_path = Path(input_file)
    if not input_path.exists():
        print(f"Error: The file '{input_path}' could not be found.")
        return
        
    output_path = args.output
    print(f"Converting '{input_path.name}' to '{output_path}'...")
    
    try:
        raw_markdown = input_path.read_text(encoding="utf-8")
        
        # Transform task lists into radio bubbles before PDF generation
        markdown_text = convert_task_lists_to_radio_dots(raw_markdown)
        
        # Initialize PDF generator and convert
        pdf = MarkdownPdf(toc_level=2)
        pdf.add_section(
            Section(markdown_text, root=str(input_path.resolve().parent)),
            user_css=args.css
        )
        pdf.save(output_path)
        
        print(f"Successfully created '{output_path}'!")
    except Exception as e:
        print(f"An error occurred during conversion: {e}")

if __name__ == "__main__":
    main()
