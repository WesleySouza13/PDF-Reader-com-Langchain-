from plugins.PdfReader import PdfPlugin
import os 
def test_PdfReader():
    file = os.path.join('pdf_test.pdf')
    response = PdfPlugin(file)
    assert isinstance(response, str)
    assert response is not None 
    