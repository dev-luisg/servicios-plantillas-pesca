

def html_comprobacion_combustible(datosSql,datosTabla):
    return f"""
        <!DOCTYPE html><html lang="es"><body>
    <div class='header' style='position: running(header);'>
        <img src='imagenes/pemex.png' alt='Logo' style='height: 40px; width: 100px; margin: 10px; opacity: 0.5;'>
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
                    <colgroup>
                    <col style="width: 18%;">
                    <col style="width: 32%;">
                    <col style="width: 20%;">
                    <col style="width: 30%;">
                    </colgroup>
                    <tr>
                        <td class='green'>ESTADO:</td>
                        <td class='valores2'>{datosSql.get("estado")}</td>
                        <td class='green'>FECHA DE REPORTE:</td>
                        <td class='valores'>{datosSql.get("fechaReporte")}</td>
                    </tr>
                    <tr>
                        <td class='green'>DONATARIO:</td>
                        <td class='valores2'>{datosSql.get("donatario")}</td>
                        <td class='green'>FECHA DE CONTRATO:</td>
                        <td class='valores'>{datosSql.get("fechaContrato")}</td>
                    </tr>
                    <tr>
                        <td class='green'>ACUERDO DE AUTORIZACIÓN:</td>
                        <td class='valores2'>{datosSql.get("acuerdoAutorizacion")}</td>
                        <td class='green'>FICHA DE AUTORIZACIÓN:</td>
                        <td class='valores'>{datosSql.get("fichaAutorizacion")}</td>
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
                <td class='valores2'>NOMBRE:</td>
                <td style='padding-left: 3px;'>{datosSql.get("firmareviso")}</td>
                <td rowspan="4" class="firma" style="vertical-align: bottom; text-align: center; font-weight: bold; padding-bottom: 10px;">
                    FIRMA Y SELLO
                </td>
            </tr>
            <tr>
                <td class='valores2'>CARGO: </td>
                <td style='padding-left: 3px;'>{datosSql.get("cargoreviso")}</td>
            </tr>
            <tr>
                <td colspan='2' style='padding-left: 3px;'>
                    <h4>{datosSql.get("declaracion")} </h4>
                </td>
            </tr>
            <tr>
                <td colspan='2'>* En caso de turbosina o diésel marino, utilizar este formato pero indicando el producto de que se trate.</td>
            </tr>

        </table>
    </div>
    {datosTabla}
    </body> </html>
    """

def data_tabla_comprobacion_combustible(datosSql):
    return f"""
        
        <tr>
            <td class="tableWidthPrincipal" style="text-align:center;">{datosSql.get("secretariadirdepequi")}</td>
            <td class="tableWidthPrincipal" style="text-align:right; padding-right: 5px;">{datosSql.get("cantidadvehgasolina", "")}</td>
            <td class="tableWidthPrincipal" style="text-align:right; padding-right: 5px;">{datosSql.get("cantidadlitrosgasolina", "")}</td>
            <td class="tableWidthPrincipal" style="text-align:right; padding-right: 5px;">{datosSql.get("cantidadvehdiesel", "")}</td>
            <td class="tableWidthPrincipal" style="text-align:right; padding-right: 5px;">{datosSql.get("cantidadlitrosdiesel", "")}</td>
            </tr>
    """

def tabla_comprobacion_combustible(datosTabla, totalCantidadVehiculosMagna, totalLitrosMagna, totalCantidadVehiculosDiesel, totalLitrosDiesel, observaciones):
    """
    Genera la tabla del reporte de comprobación de combustible
    - Si hay menos de 5 registros, se agregan filas vacías hasta completar 5
    - Si no hay registros, se generan 6 filas vacías
    """

    # Contar las filas actuales en datosTabla
    filas_actuales = datosTabla.count("<tr>")

    # Calcular cuántas faltan para llegar a 6
    filas_faltantes = max(0, 5 - filas_actuales)

    # Generar las filas vacías necesarias
    filas_vacias = ""
    for _ in range(filas_faltantes):
        filas_vacias += """
            <tr>
                <td class="tableWidthPrincipal" style="height:30px;">&nbsp;</td>
                <td class="tableWidthPrincipal" style="height:30px;">&nbsp;</td>
                <td class="tableWidthPrincipal" style="height:30px;">&nbsp;</td>
                <td class="tableWidthPrincipal" style="height:30px;">&nbsp;</td>
                <td class="tableWidthPrincipal" style="height:30px;">&nbsp;</td>
            </tr>
        """

    return f"""
        <table> 
            {datosTabla}
            {filas_vacias}
            <tr>
                <td class="tableWidthPrincipal"><strong>TOTAL</strong></td>
                <td class="tableWidthPrincipal" style="text-align:right; padding-right: 5px;">{totalCantidadVehiculosMagna}</td>
                <td class="tableWidthPrincipal" style="text-align:right; padding-right: 5px;">{totalLitrosMagna}</td>
                <td class="tableWidthPrincipal" style="text-align:right; padding-right: 5px;">{totalCantidadVehiculosDiesel}</td>
                <td class="tableWidthPrincipal" style="text-align:right; padding-right: 5px;">{totalLitrosDiesel}</td>
            </tr>
            <tr>
                <td class='valores2'>OBSERVACIONES:</td>
                <td colspan="4">{observaciones}</td>
            </tr>
        </table>
    """
