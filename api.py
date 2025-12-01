from fastapi import FastAPI, File, UploadFile, Form
from plugins.PdfReader import PdfPlugin
from langchain_community.chat_models import ChatOllama
from prompt_eng.agent_prompt import PromptEng
import traceback
app = FastAPI()
@app.get('/')
def home():
    return {'serviço':'OK'}
async def PdfUpload(file:UploadFile = File(...)):
    return await PdfPlugin(file)

@app.post('/inference')
async def inference(question:str = Form(...), file: UploadFile=File(...)):
    try:
        """"passe o payload com esse formato: 
        
        {
            'question':'pergunta que quer fazer',
            'file': arquivo.pdf
        }
        """
        print(f'lendo arquivo pdf')
        text = await PdfUpload(file=file)
        model = ChatOllama(model='llama3')
        obj = PromptEng()
        
        prompt = obj.MainPrompt(question, text)
        response = model.invoke(prompt)
        return response.content
    except Exception as e:
        traceback.print_exc()
        return {'Erro:':str(e)}