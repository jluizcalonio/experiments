import PyPDF2
import os

os.chdir("C:\\Users\\ariel\\OneDrive\\Documentos\\Livros\\Inglês")
pdf_file = open("Jane Straus, Mignon Fogarty - The Blue Book of Grammar and Punctuation-Jossey-Bass (2007).pdf", "rb")
reader = PyPDF2.PdfReader(pdf_file)
print(len(reader.pages))
page = reader.pages[83]
page_text = page.extract_text()
print(page_text)
