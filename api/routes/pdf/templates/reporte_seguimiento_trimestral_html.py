

def html_reporte_seguimiento_trimestral(datosSql,datosTabla):
    return f"""
        <!DOCTYPE html><html lang="es"><body>
    <div class='header' style='position: running(header);'>
        
        <div>
            <div class='first-table'>
                <table >
                    <tr >
                        <td style="text-align: center; border-color:white" ><img src='imagenes/pemex.png' style='width: 150px;'></td>
                        <td style="text-align: center; border-color:white"><h2>FORMATO DE SEGUIMIENTO TRIMESTRAL DE DONACIÓN (FSDE) </h2></strong></td>
                    </tr>
                    
                    
                </table>
            </div>
            <div class='second-table'>
                <table>
                    
                    <tr>
                        <td class='green' colspan='6' style='text-align: center;'>DATOS DEL DONATARIO</td>
                    </tr>
                    <tr>
                        <td style='width: 150px;'>ESTADO:</td>
                        <td class='data' colspan='3'>{datosSql.get("estado")}</td>
                        <td >FECHA DE INFORME</td>
                        <td class='data'>{datosSql.get("fechareporte")}</td>
                    </tr>
                    <tr>
                        <td >DONATARIO:</td>
                        <td colspan='3'>{datosSql.get("donatario")}</td>
                        <td >TRIMESTRE:</td>
                        <td>{datosSql.get("numreporte")}</td>
                    </tr>
                    <tr>
                        <td >ACUERDO DE AUTORIZACIÓN:</td>
                        <td>{datosSql.get("acuerdoautorizacion")}</td>
                        <td >FICHA DE AUTORIZACIÓN:</td>
                        <td>{datosSql.get("fichaautorizacion")}</td>
                        <td >FICHA DE FIRMA DE CONTRATO:</td>
                        <td>{datosSql.get("fechacontrato")}</td>
                    </tr>
                    
               
                        
                    </table>
                </div>
            </div>
        </div>
    </div>

    <div class='footer' style='position: running(footer);'>

       <table style=' border: 1px solid black; font-size: 14px; margin-top: 10px;'>
        <tr style='border: 1px solid black; '>
            <td style='border: 1px solid black; width:100px; padding-left:10px'>NOMBRE:</td>
            <td style='border: 1px solid black; width:1000px;padding-left:10px'>{datosSql.get("firmareviso")}</td>

        </tr>
        <tr style='border: 1px solid black; '>
            <td style='border: 1px solid black; width:100px; padding-left:10px'> CARGO: </td>
            <td style='border: 1px solid black; width:1000px; padding-left:10px'>{datosSql.get("cargoreviso")}</td>
        </tr >
       <table>
        <tr style='border: 1px solid black;'>
            <td style='border: 1px solid black; width:900px; height:100px'>
            <h4>
            {datosSql.get("declaracion")} <br>
             </h4>
            </td>
            <td style='border: 1px solid black; width:500px; height:100px; text-align: center;   vertical-align: bottom;'>FIRMA Y SELLO </td>
        </tr>
      </table>
    </table>
    </div>
    {datosTabla}
    </body> </html>
    """

def data_reporte_seguimiento_trimestral_html(datosSql):
    return f"""
        
        <tr><td class="tableWidthPrincipal" style="text-align:center;width: 150px">{datosSql.get("producto") or ""}</td><td class="tableWidthPrincipal" style="text-align:center;width: 145px">{datosSql.get("prodautorizado") or ""}</td><td class="tableWidthPrincipal" style="text-align:center;width: 150px">{datosSql.get("retacum") or ""}</td><td class="tableWidthPrincipal" style="text-align:center;width: 152px">{datosSql.get("apliacum") or ""}</td></tr>
        
    """
def tabla_reporte_seguimiento_trimestral_html(datosTabla):
    return f"""
        <table> 
        <tr>
                            <td rowspan='2' class='green tableWidthPrincipal' style='text-align: center; width:205px'>PRODUCTOS</td>
                            <td rowspan='2' class='green tableWidthPrincipal' style='text-align: center; width:205px'>CANTIDAD AUTORIZADA</td>
                            <td class='green tableWidthPrincipal' style='text-align: center; width:205px'>RETIRADO DE PEMEX</td>
                            <td class='green tableWidthPrincipal' style='text-align: center; width:205px'>APLICADO POR EL DONATARIO</td>
                            
                        </tr>
                        <tr>
                            <td class='green tableWidthPrincipal' style='text-align: center; width:205px'>ACUMULADO AL TRIMESTRE</td>
                            <td class='green tableWidthPrincipal' style='text-align: center; width:205px'>ACUMULADO AL TRIMESTRE</td>
                        </tr>
                        
            {datosTabla}
                <tr>
                <td colspan="4"> OBSERVACIONES:</td>
                </tr>
        </table>
    """