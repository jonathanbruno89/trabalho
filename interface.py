import tkinter
import PyPDF2
from tkinter import filedialog
import requests

url = "https://date.nager.at/api/v3/PublicHolidays/2025/BR"

payload = {}
headers = {
  'accept': 'application/json',
  'X-CSRF-TOKEN': 'pYBqfz7tfH5NFeqA2YXNhdZIsqRCMmef6FjOTNJz'
  }

response = requests.request("GET", url, headers=headers, data=payload)

print(response.text)


def Exemplo():
    root = tkinter.Tk()
    root.title("Titulo da janela")
    root.resizable(True, True)
    
    test = tkinter.Button(root, text="LerPdf")
    test['command'] = LerPdf
    test.pack()
            
        
    root.mainloop()




   
def Get_text_from_PDFfiles_usingPyPDF2(in_PdfFile):  
    reader = PyPDF2.PdfReader(in_PdfFile) 
    datas = reader.pages[0].extract_text().split("\n")
    for dataDaVez in datas:
        if dataDaVez.strip() in response.text:
            print(dataDaVez)

    

def LerPdf():
    caminho_arquivo = filedialog.askopenfilename(
        title="Selecione um arquivo PDF",
        filetypes =[("Arquivo PDF","pdf",)]
        )

    Get_text_from_PDFfiles_usingPyPDF2(r"C:\Users\202504470123\Downloads\Trabalho\Trabalho\Lista de datas.pdf")





    

    
   

Exemplo()
