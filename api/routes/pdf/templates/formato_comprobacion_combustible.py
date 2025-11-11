

def html_comprobacion_combustible(datosSql,datosTabla):
    return f"""
        <!DOCTYPE html><html lang="es"><body>
    <div class='header' style='position: running(header);'>
        <img src='imagenes/pemex.png' alt='Logo' style='height: 50px; width: 100px; margin: 10px;'>
        <div class='container'>
            <div class='first-table'>
                <table>
                    <tr>
                        <td><strong><h2>FORMATO DE REPORTE DE COMPROBACIÓN DE COMBUSTIBLE (FRCC)</h2></strong></td>
                        <td rowspan='4' class='firma'><img src='imagenes/logo_gob_1.png' alt='Logo' style='width: 200px; margin: 10px;'></td>
                    </tr>
                    <tr>
                        <td class='empty'></td>
                    </tr>
                    <tr>
                        <td style='text-align: center;'><strong>(RESUMEN POR SECRETARÍA, DIRECCIÓN, DEPARTAMENTO O EQUIVALENTE)</strong></td>
                    </tr>
                    <tr>
                        <td class='empty'></td>
                    </tr>
                </table>
            </div>
            <div class='second-table'>
                <table>
                    <tr>
                        <td class='green'>ESTADO:</td>
                        <td>{datosSql.get("estado")}</td>
                        <td class='green'>FECHA DE REPORTE:</td>
                        <td>{datosSql.get("fechaReporte")}</td>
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
                    </tr>
                </table>
                <div class='third-table'>
                    <table>
                        <tr>
                            <td class='green tableWidthPrincipal' style='text-align: center; width:205px'>SECRETARIA, DIRECCIÓN, DEPARTAMENTO, O EQUIVALENTE:</td>
                            <td class='green tableWidthPrincipal' style='text-align: center; width:205px'>CANTIDAD DE VEHÍCULOS A GASOLINA MAGNA:</td>
                            <td class='green tableWidthPrincipal' style='text-align: center; width:205px'>CANTIDAD DE LITROS A GASOLINA MAGNA:</td>
                            <td class='green tableWidthPrincipal' style='text-align: center; width:205px'>CANTIDAD DE VEHÍCULOS A DIESEL:</td>
                            <td class='green tableWidthPrincipal' style='text-align: center; width:205px'>CANTIDAD DE LITROS A DIESEL:</td>
                        </tr>
                    </table>
                </div>
            </div>
        </div>
    </div>

    <div class='footer' style='position: running(footer);'>
        <!-- Tu footer aquí -->
        <table></table>
        <table>
            <tr>
                <td>NOMBRE:</td>
                <td>{datosSql.get("firmareviso")}</td>
                <td rowspan='4' class='firma'> </td>
            </tr>
            <tr>
                <td> CARGO: </td>
                <td>{datosSql.get("cargoreviso")}</td>
            </tr>
            <tr>
                <td colspan='2'>
                    <h4>{datosSql.get("declaracion")} </h4>
                </td>
            </tr>
            <tr>
                <td colspan='2'>*En caso de turbosina o diésel marino, utilizar este formato pero indicando el producto de que se trate.</td>
            </tr>
        </table>
    </div>
    {datosTabla}
    </body> </html>
    """

def data_tabla_comprobacion_combustible(datosSql):
    return f"""
        
        <tr><td class="tableWidthPrincipal" style="text-align:center"> {datosSql.get("secretariadirdepequi")}  </td><td class="tableWidthPrincipal" style="text-align:right">{datosSql.get("cantidadvehgasolina", "")}</td><td class="tableWidthPrincipal" style="text-align:right">{datosSql.get("cantidadlitrosgasolina", "")}</td><td class="tableWidthPrincipal" style="text-align:right">{datosSql.get("cantidadvehdiesel", "")}</td><td class="tableWidthPrincipal" style="text-align:right">{datosSql.get("cantidadlitrosdiesel", "")}</td></tr>
        
    """
def tabla_comprobacion_combustible(datosTabla,totalCantidadVehiculosMagna,totalLitrosMagna,totalCantidadVehiculosDiesel,totalLitrosDiesel,observaciones):
    return f"""
        <table> 
            {datosTabla}
            <tr><td class="tableWidthPrincipal">TOTAL</td><td class="tableWidthPrincipal" style="text-align:right">{totalCantidadVehiculosMagna}</td><td class="tableWidthPrincipal" style="text-align:right">{totalLitrosMagna}</td><td class="tableWidthPrincipal" style="text-align:right">{totalCantidadVehiculosDiesel}</td><td class="tableWidthPrincipal" style="text-align:right">{totalLitrosDiesel}</td></tr><tr><td>OBSERVACIONES</td><td colspan="4">{observaciones}</td></tr>
        </table>'
    """