from langchain_core.tools import tool
import io
import PyPDF2
import requests

@tool
def read_pdf(url: str) -> str:
    """Read and extract text from a PDF file given its URL

    Args:
        url (str): The URL of the PDF file to read

    Returns:
        str: The extracted text content from the PDF
    """
    
    
    # url="http://arxiv.org/pdf/2508.13143v1"
    
    try:
        #step 1: Access PDF via URL
        response = requests.get(url)




        #step 2 : Convert to Bytes
        '''
        Without io.BytesIO, you’d have to:

        Save the file to disk with open("file.pdf", "wb") and write the bytes.

        Re-open it with open("file.pdf", "rb") for the PDF library.

        io.BytesIO skips all that and works directly in memory. 🚀
        '''
        pdf_file = io.BytesIO(response.content)


        #step 3: Retrieve Text from PDF
        pdf_reader = PyPDF2.PdfReader(pdf_file)
    
        num_pages = len(pdf_reader.pages)


        #extract text from all pages
        text = ""
        for i, page in enumerate(pdf_reader.pages, 1):
            print(f"Extracting text from page {i}/{num_pages}")
            text += page.extract_text() + "\n"
            
        print(f"Successfully extracted {len(text)} characters and text from {num_pages} pages")
        return text.strip()

    except:
        print(f"Failed to extract text from PDF: {url}")
        return ""


# url="http://arxiv.org/pdf/2508.13143v1"
# print(read_pdf(url))