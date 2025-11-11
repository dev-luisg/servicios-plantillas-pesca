

def html_reporte_relacion_parque_vehicular(datosSql,datosTabla):
    return f"""
        <!DOCTYPE html><html lang="es"><body>
    <div class='header' style='position: running(header);'>
        
        <div class='container'>
            <div class='first-table'>
                <table style=''>
                    <tr >
                        <td style="border-right: 1pt solid white; text-align: center; " ><img src='imagenes/pemex.png' style='width: 150px;'></td>
                        <td style="text-align: center;"><h2>REPORTE DE COMPROBACIÓN DE APLICACIÓN DE COMBUSTIBLES<br>RELACIÓN DE PARQUE VEHICULAR</h2></strong></td>
                    </tr>
                    
                    
                </table>
            </div>
            <div class='second-table'>
                <table>
                    <tr>
                        <td rowspan='5' class='firma'><img src='imagenes/logo_gob_1.png' alt='Logo' style='width: 200px; margin: 10px;'></td>

                    </tr>
                    <tr>
                        <td class='green'>ESTADO:</td>
                        <td class='data'>{datosSql.get("estado")}</td>
                        <td class='green'>FECHA DE REPORTE:</td>
                        <td>{datosSql.get("fechaReporte")}</td>
                    </tr>
                    <tr>
                        <td class='green'>MUNICIPIO:</td>
                        <td class='data'>{datosSql.get("municipio")}</td>
                        <td class='green'>INDICAR NÚMERO DE REPORTE TRIMESTRAL:</td>
                        <td class='data'>{datosSql.get("numeroReporteTrimestral")}</td>
                    </tr>
                    <tr>
                        <td class='green'>DONATARIO:</td>
                        <td>{datosSql.get("donatario")}</td>
                        <td class='green'>FECHA DE CONTRATO:</td>
                        <td>{datosSql.get("fechaContrato")}</td>
                    </tr>
                    <tr>
                        <td class='green'>ACUERDO DE AUTORIZACIÓN:</td>
                        <td>{datosSql.get("acuerdoAutorizacion")}</td>
                        <td class='green'>FICHA DE AUTORIZACIÓN:</td>
                        <td>{datosSql.get("fichaAutorizacion")}</td>
                    </tr>
                    <tr>
                        <td class='empty'></td>
                        <td class='empty'></td>
                        <td class='empty'></td>
                        <td class='empty'></td>
                        <td class='empty'></td>
                    </tr>
               
                        <tr>
                            <td rowspan='3' class='green tableWidthPrincipal' style='text-align: center; width:205px'>SECRETARIA, DIRECCIÓN, DEPARTAMENTO, O EQUIVALENTE:</td>
                            <td class='green tableWidthPrincipal' style='text-align: center; width:205px'>AUTORIZADO MAGNA:</td>
                            <td>{datosSql.get("autorizadoMagna")}</td>
                            <td class='green tableWidthPrincipal' style='text-align: center; width:205px'>RETIRADO MAGNA:</td>
                            <td>{datosSql.get("retiradoMagna")}</td>
                        </tr>
                        <tr>
                            <td class='green tableWidthPrincipal' style='text-align: center; width:205px'>AUTORIZADO DIESEL:</td>
                            <td>{datosSql.get("autorizadoDiesel")}</td>
                            <td class='green tableWidthPrincipal' style='text-align: center; width:205px'>RETIRADO DIESEL:</td>
                            <td>{datosSql.get("retiradoDiesel")}</td>
                        </tr>
                        <tr>
                            <td class='green tableWidthPrincipal' style='text-align: center; width:205px'>PLACAS O NUMERO DE IDENTIFICACIÓN:</td>
                            <td class='green tableWidthPrincipal' style='text-align: center; width:205px'>MARCA:</td>
                            <td class='green tableWidthPrincipal' style='text-align: center; width:205px'>TIPO:</td>
                            <td class='green tableWidthPrincipal' style='text-align: center; width:205px'>MODELO(AÑO)/COMBUSTIBLE:</td>
                        </tr>
                    </table>
                </div>
            </div>
        </div>
    </div>

    <div class='footer' style='position: running(footer);'>

        <table style='width: 100%;'>
              <tr>
                <td colspan='2' style='width: 40%; text-align:center'>ELABORÓ</td>
                <td style='width: 20%; text-align:center'>SELLO</td>
                <td colspan='2' style='width: 40%; text-align:center'>REVISÓ</td>
            </tr>
            <tr>
                <td class='green' > FIRMA: </td>
                <td style='width:350px;' ></td>
                <td rowspan='2' class='firma'></td>
                <td class='green' > FIRMA: </td>
                <td style='width:350px;' ></td>
            </tr>
            <tr>
                <td class='green'> NOMBRE Y CARGO: </td>
                <td style='width:350px; text-align:center'>{datosSql.get("cargo")}</td>

                <td class='green'>  NOMBRE Y CARGO: </td>
                <td style='width:350px; text-align:center'>{datosSql.get("firmareviso")} {datosSql.get("cargoreviso")}</td>
            </tr>
        </table>
    </div>
    {datosTabla}
    </body> </html>
    """

def data_reporte_comprobacion_parque_vehicular(datosSql):
    return f"""
        
        <tr><td class="tableWidthPrincipal" style="text-align:center; width: 23%"> {datosSql.get("secretariadirdepequi")}  </td><td class="tableWidthPrincipal" style="text-align:right;width: 150px">{datosSql.get("numero_identificacion", "")}</td><td class="tableWidthPrincipal" style="text-align:right;width: 145px">{datosSql.get("marca_motor", "")}</td><td class="tableWidthPrincipal" style="text-align:right;width: 150px">{datosSql.get("tipo_motor", "")}</td><td class="tableWidthPrincipal" style="text-align:right;width: 152px">{datosSql.get("desc_producto", "")}</td></tr>
        
    """
def tabla_reporte_comprobacion_parque_vehicular(datosTabla):
    return f"""
        <table> 
            {datosTabla}
        </table>
    """