from pydantic import BaseModel

class HtmlContent(BaseModel):  
    header: str
    body: str
    footer: str
    css: str

class ParqueVehicular(BaseModel):
    estado: str
    fechaReporte:str
    municipio:str
    reporteTrimestal:str
    donatario:str
    fechaContrato:str
    acuerdoAutorizacion:str
    fichaAutorizacion:str
    autorizadoDiesel:str
    retiradoDiesel:str
    autorizadoMagna:str
    retiradoMagna:str
    firmaElaboro:str
    nombreElaboro:str
    firmaReviso:str
    nombreReviso:str

class ParqueVehicularTable(BaseModel):
    secretaria:str
    placas:str
    marca:str
    tipo:str
    modelo:str

class RelacionParqueVehicularPost(BaseModel):
    html:HtmlContent
    dataContent:ParqueVehicular
    dataTable: list[ParqueVehicularTable]


class ContentData(BaseModel):
    imagen:str
    texto:str

class BodyForHtmlToPdf(BaseModel):
    data: list[ContentData] | None = None
    html: HtmlContent

class Response(BaseModel):
    pdf_base64: str
    hash:str | None = None

