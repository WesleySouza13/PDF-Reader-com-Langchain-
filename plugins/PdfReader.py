from PyPDF2 import PdfReader
import asyncio
from io import BytesIO
path = 'C:\\Users\\souza\\OneDrive\\Área de Trabalho\\LLM langchain\\pdf_test.pdf'
async def PdfPlugin(file):
    if file is not None:
        try:
            pdf_bytes = await file.read()
            pdf_stream = BytesIO(pdf_bytes)
            reader = PdfReader(pdf_stream)
            text = ''
            for pages in reader.pages:
                text += pages.extract_text() + '\n'
                return text 
        except Exception as e:
            return {f'erro: {e}'}
        return None
