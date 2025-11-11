from io import BytesIO
from datetime import datetime
from fastapi.exceptions import RequestValidationError
import os
from fastapi.params import Depends
from fastapi.responses import StreamingResponse
import base64
import locale
from fastapi import APIRouter, HTTPException
from routes.pdf.pdf_models import *
from weasyprint.text.fonts import FontConfiguration
from weasyprint import HTML, CSS
from .templates.formato_comprobacion_combustible import html_comprobacion_combustible,data_tabla_comprobacion_combustible,tabla_comprobacion_combustible
from .templates.formato_comprobacion_combustible_css import FORMATO_COMPROBACION_COMBUSTIBLE_CSS 
from .templates.formato_comprobacion_combustible_fotografico import table,html_formato_comprobacion_combustible_fotografico
from .templates.formato_comprobacion_combustible_fotografico_css import FORMATO_COMPROBACION_COMBUSTIBLE_FOTOGRAFICO_CSS
from .templates.bitacora_comprobacion_combustible_html import bitacora_comprobacion_combustible_head,table_bitacora_comprobacion_combustible,info_table,html_bitacora_comprobacion_combustible
from .templates.bitacora_comprobacion_combustible_css import BITACORA_COMPROBACION_COMBUSTIBLE_CSS
from .templates.formato_reporte_reconocimiento_pemex_html import table_reporte_reconocimiento_pemex,formato_reporte_reconocimiento_pemex_html
from .templates.formato_reporte_reconocimiento_pemex_css import FORMATO_REPORTE_RECONOCIMIENTO_PEMEX_CSS
from .templates.reporte_relacion_parque_vehicular_html import html_reporte_relacion_parque_vehicular,data_reporte_comprobacion_parque_vehicular,tabla_reporte_comprobacion_parque_vehicular
from .templates.reporte_relacion_parque_vehicular_css import REPORTE_RELACION_PARQUE_VEHICULAR_CSS
from .templates.reporte_seguimiento_trimestral_html import html_reporte_seguimiento_trimestral,tabla_reporte_seguimiento_trimestral_html,data_reporte_seguimiento_trimestral_html
from .templates.reporte_seguimiento_trimestral_css import REPORTE_SEGUIMIENTO_TRIMESTRAL
from .sql.consultas import seguimiento_trimestral_sql,Bitacora_comprobacion_combustible_sql_fecha,parque_vehicular_sql,formato_comprobacion_combustible_sql,formato_comprobacion_combustible_fotografico_sql, formato_reporte_reconocimiento_pemex_sql,Bitacora_comprobacion_combustible_sql
from db import get_session
from sqlmodel import Session,text

font_config = FontConfiguration()

pdf_router= APIRouter()

locale.setlocale(locale.LC_TIME, 'es_ES.UTF-8')

@pdf_router.get("/test")
async def root():
    return {"message": "Hello World"}




@pdf_router.get("/relacion_parque_vehicular")
async def relacion_parque_vehicular( id_organizacion_contrato:int,periodo:int,session: Session=Depends(get_session)): 


    dinamicTable=""

    try:
        datos = session.exec(text(parque_vehicular_sql(id_organizacion_contrato,periodo)))
    except Exception as e:
          raise HTTPException(status_code=400, detail=f"Error al ejecutar la consulta SQL: {str(e)}")
    rows = list(datos)

    for cont, row in enumerate(rows):
        sqlData = dict(row._mapping)
        dinamicTable+=f'{data_reporte_comprobacion_parque_vehicular(sqlData)}'
        if cont==0:
            data={"estado":sqlData.get("estado"),
            "municipio":sqlData.get("municipio"),
            "donatario":sqlData.get("donatario"),
            "fechaReporte":sqlData.get("fechareporte"),
            "acuerdoAutorizacion":sqlData.get("acuerdoautorizacion"),
            "numeroReporteTrimestral":sqlData.get("numreporte"),
            "fechaContrato":sqlData.get("fechacontrato"),
            "fichaAutorizacion":sqlData.get("fichaautorizacion"),
            "autorizadoMagna":sqlData.get("cantidadlitrosgasolinaaut"),
            "autorizadoDiesel":sqlData.get("cantidadlitrosdieselaut"),
            "retiradoMagna":sqlData.get("cantidadlitrosgasolinaret"),
            "retiradoDiesel":sqlData.get("cantidadlitrosdieselret"),
            "firmareviso":sqlData.get("firmareviso"),
            "cargoreviso":sqlData.get("cargoreviso"),
            }

    
    tabla=tabla_reporte_comprobacion_parque_vehicular(dinamicTable)

    html=html_reporte_relacion_parque_vehicular(data,tabla)  
    return convertirPDFbytes(html,REPORTE_RELACION_PARQUE_VEHICULAR_CSS)

@pdf_router.get("/formato_comprobacion_combustible")
async def formato_comprobacion_combustible(id_organizacion_contrato: int,session: Session=Depends(get_session)):
    css=FORMATO_COMPROBACION_COMBUSTIBLE_CSS

    try:
        datos = session.exec(text(formato_comprobacion_combustible_sql(id_organizacion_contrato)))

    except Exception as e:
          raise HTTPException(status_code=400, detail=f"Error al ejecutar la consulta SQL: {str(e)}")

    rows = list(datos)

    if not rows:
        raise HTTPException(status_code=404, detail="No se encontraron datos para el id proporcionado.")

    dinamicTable,observaciones="",""
    totalCantidadVehiculosMagna,totalCantidadVehiculosDiesel,totalLitrosMagna,totalLitrosDiesel=0,0,0,0
    for cont,row in enumerate(rows):
        sqlData = dict(row._mapping)
        totalCantidadVehiculosMagna=sqlData.get("cantidadvehgasolina")+totalCantidadVehiculosMagna
        totalLitrosMagna=sqlData.get("cantidadlitrosgasolina")+totalLitrosMagna
        totalCantidadVehiculosDiesel=sqlData.get("cantidadvehdiesel")+totalCantidadVehiculosDiesel
        totalLitrosDiesel=sqlData.get("cantidadlitrosdiesel")+totalLitrosDiesel
        dinamicTable+=f'{data_tabla_comprobacion_combustible(sqlData)}'

        if cont==0:
            data={"estado":sqlData.get("estado"),
            "fechaReporte":sqlData.get("fechareporte"),
            "donatario":sqlData.get("donatario"),
            "fechaContrato":sqlData.get("fechacontrato"),
            "acuerdoAutorizacion":sqlData.get("acuerdoautorizacion"),
            "fichaAutorizacion":sqlData.get("fichaautorizacion"),
            "observaciones":sqlData.get("observaciones"),
            "firmareviso":sqlData.get("firmareviso"),
            "cargoreviso":sqlData.get("cargoreviso"),
            "declaracion":sqlData.get("declaracion")
            }

    tabla=tabla_comprobacion_combustible(dinamicTable,totalCantidadVehiculosMagna,totalLitrosMagna,totalCantidadVehiculosDiesel,totalLitrosDiesel,observaciones)
    html=html_comprobacion_combustible(data,tabla)  

    return convertirPDFbytes(html,css)

@pdf_router.get("/formato_comprobacion_combustible_fotografico")
async def formato_comprobacion_combustible_fotografico(id_organizacion_contrato: int,session: Session=Depends(get_session)):

    try:
        embarcaciones = session.exec(text(formato_comprobacion_combustible_fotografico_sql(id_organizacion_contrato)))
        
    except Exception as e:
          raise HTTPException(status_code=400, detail=f"Error al ejecutar la consulta SQL: {str(e)}")
    html=""
    dinamicTable=""
    rows=list(embarcaciones)
   
    if not rows:
        raise HTTPException(status_code=404, detail="No se encontraron datos para el id proporcionado.")
    
    for count,row in enumerate(rows):
        datosSql = dict(row._mapping)
        dinamicTable+=table(datosSql)
        
        if count== len(rows)-1:
            html+=html_formato_comprobacion_combustible_fotografico(datosSql,dinamicTable)


    return convertirPDFbytes(html,FORMATO_COMPROBACION_COMBUSTIBLE_FOTOGRAFICO_CSS)

@pdf_router.get("/bitacora_comprobacion_combustible")
async def bitacora_comprobacion_combustible(periodo:int ,id_organizacion_contrato:int,session: Session=Depends(get_session)):
    
    try:
        fechas = session.exec(text(Bitacora_comprobacion_combustible_sql_fecha(periodo)))
    except Exception as e:
          raise HTTPException(status_code=400, detail=f"Error al ejecutar la consulta SQL: {str(e)}")
    rows_fecha = list(fechas)
    if not rows_fecha:
        raise HTTPException(status_code=404, detail="No se encontraron datos para el periodo proporcionado.")
    
    fecha_inicio=rows_fecha[0][0]
    fecha_fin=rows_fecha[0][1]
    
    try:
        sqlResponse = session.exec(text(Bitacora_comprobacion_combustible_sql(id_organizacion_contrato,fecha_inicio,fecha_fin)))
    except Exception as e:
          raise HTTPException(status_code=400, detail=f"Error al ejecutar la consulta SQL: {str(e)}")
    datosSql={}
    total_litros=0
    rows = list(sqlResponse)
    informationTable = ""
    dataTable=""
    for contador, row in enumerate(rows):
        datosSql = dict(row._mapping)

        if contador == 0:
            numeroIdentificacion = datosSql.get("numero_identificacion")

        if (datosSql.get("numero_identificacion") != numeroIdentificacion):
                dataTable+=f'{bitacora_comprobacion_combustible_head(datosSql,numeroIdentificacion)} {table_bitacora_comprobacion_combustible(informationTable,total_litros)}'
                informationTable=""
                total_litros=0
                numeroIdentificacion=datosSql.get("numero_identificacion")

        total_litros += datosSql.get("litros_aplicacion", 0)
        informationTable+=info_table(datosSql)

        if contador == len(rows) - 1:
                dataTable+=f'{bitacora_comprobacion_combustible_head(datosSql,numeroIdentificacion)} {table_bitacora_comprobacion_combustible(informationTable,total_litros)}'

    if not datosSql:
        raise HTTPException(status_code=404, detail="No se encontraron datos para el id proporcionado.")

    return convertirPDFbytes(html_bitacora_comprobacion_combustible(datosSql.get("nombre_representante"), datosSql.get("nombre_representante"), dataTable), BITACORA_COMPROBACION_COMBUSTIBLE_CSS)
      
@pdf_router.get("/formato_reporte_reconocimiento_pemex")
async def formato_reporte_reconocimiento_pemex(id_organizacion_contrato: int,session: Session=Depends(get_session)):

    try:
    
        embarcaciones = session.exec(text(formato_reporte_reconocimiento_pemex_sql(id_organizacion_contrato)))
        
    except Exception as e:
          raise HTTPException(status_code=400, detail=f"Error al ejecutar la consulta SQL: {str(e)}")
    html=""
    dinamicTable=""
    rows=list(embarcaciones)
   
    if not rows:
        raise HTTPException(status_code=404, detail="No se encontraron datos para el id proporcionado.")
    
    for count,row in enumerate(rows):
        datosSql = dict(row._mapping)
        
        if count== 0:
             data={"estado":datosSql.get("estado",""),
                   "fechaReporte":datosSql.get("fechareporte",""),
                   "donatario":datosSql.get("donatario",""),
                   "fechaContrato":datosSql.get("fechacontrato",""),
                   "acuerdoAutorizacion":datosSql.get("acuerdoautorizacion",""),
                   "fichaAutorizacion":datosSql.get("fichaautorizacion",""),
                   "firmaReviso":datosSql.get("firmareviso",""),
                   "cargoreviso":datosSql.get("cargoreviso",""),
                   "declaracion":datosSql.get("declaracion",""),
                   "imagen1":datosSql.get("foto","")
                   }
    data["imagen2"] = datosSql.get("foto", "")
             
    dinamicTable+=table_reporte_reconocimiento_pemex(data)
    html+=formato_reporte_reconocimiento_pemex_html(data,dinamicTable)

    return convertirPDFbytes(html,FORMATO_REPORTE_RECONOCIMIENTO_PEMEX_CSS)

@pdf_router.get("/seguimiento_trimestral")
async def seguimiento_trimestral(id_organizacion_contrato: int,session: Session=Depends(get_session)):
      
    
    try:
        query = seguimiento_trimestral_sql(id_organizacion_contrato)
        result = session.exec(text(query))
    except Exception as e:
          raise HTTPException(status_code=400, detail=f"Error al ejecutar la consulta SQL: {str(e)}")
    rows=list(result)
    dinamicTable=""
    for row in rows: 
        sqlData = dict(row._mapping)   
        dinamicTable+=f'{data_reporte_seguimiento_trimestral_html(sqlData)}'

   
    tabla=tabla_reporte_seguimiento_trimestral_html(dinamicTable)

    html=html_reporte_seguimiento_trimestral(sqlData,tabla)  
    return convertirPDFbytes(html,REPORTE_SEGUIMIENTO_TRIMESTRAL)
     
        
def convertirPDF(html_content,html_css):
    pdf_io = BytesIO()
    html=HTML(string=html_content, base_url='api')
    css = CSS(string=html_css,font_config=font_config)
    html.write_pdf(
    pdf_io, stylesheets=[css],
    font_config=font_config)
    pdf_io.seek(0)
            
    pdf_bytes = pdf_io.read()
    pdf_base64 = base64.b64encode(pdf_bytes).decode("utf-8")

    return pdf_base64

def convertirPDFbytes(html_content,html_css):
    pdf_io = BytesIO()
    html=HTML(string=html_content, base_url='api')
    css = CSS(string=html_css,font_config=font_config)
    html.write_pdf(
    pdf_io, stylesheets=[css],
    font_config=font_config)
    pdf_io.seek(0)
    return StreamingResponse(
    pdf_io,
    media_type="application/pdf",
    headers={"Content-Disposition": "inline; filename=output.pdf"}
)