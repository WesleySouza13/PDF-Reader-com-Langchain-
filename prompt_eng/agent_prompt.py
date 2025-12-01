class PromptEng():
    def MainPrompt(self, input:str, doc:str):
        if input is not None and doc is not None:
            try:
                self.prompt = f"voce é um agente especialista em ler pdfs, com base ao documento abaixo:{doc}, responda a pergunta {input}"
                return self.prompt
            except Exception as e:
                return None