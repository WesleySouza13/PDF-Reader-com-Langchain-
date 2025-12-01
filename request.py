import requests

url = 'http://127.0.0.1:8000/inference'

with open("pdf_test.pdf", "rb") as f:
    files = {
        'file': ('pdf_test.pdf', f, 'application/pdf')
    }
    data = {
        'question': 'resuma esse pdf'
    }
    response = requests.post(url, files=files, data=data)
    print(response.status_code)
    try:
        print(response.json())
    except Exception as e:
        print(f'erro:{e}')
        print(response.text)
