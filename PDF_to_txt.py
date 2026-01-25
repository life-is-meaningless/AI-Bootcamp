import PyPDF2

def pdf_to_text(input_pdf_path, text_filename = "txt_file.txt"):
    text_file = ""
    with open(input_pdf_path, "rb") as pdf_file:
        reader = PyPDF2.PdfReader(pdf_file)
        for page in reader.pages:
            for text in page.extract_text():
                if text:
                    text_file += text

    with open(text_filename, "w") as f:
        f.write(text_file)
    print("txt file created.")

pdf_to_text("story.pdf")