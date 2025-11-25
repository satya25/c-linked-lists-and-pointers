import os
import markdown2
import pdfkit

input_dir = os.getcwd()
output_dir = os.path.join(input_dir, "pdf-lessons")
os.makedirs(output_dir, exist_ok=True)

def md_to_pdf(md_file, pdf_file):
    with open(md_file, "r", encoding="utf-8") as f:
        md_content = f.read()
    html_content = markdown2.markdown(md_content, extras=["fenced-code-blocks", "tables"])
    pdfkit.from_string(html_content, pdf_file)

def main():
    for file in os.listdir(input_dir):
        if file.endswith(".md"):
            md_path = os.path.join(input_dir, file)
            pdf_name = os.path.splitext(file)[0] + ".pdf"
            pdf_path = os.path.join(output_dir, pdf_name)
            print(f"Converting {file} -> {pdf_path}")
            md_to_pdf(md_path, pdf_path)

if __name__ == "__main__":
    main()
