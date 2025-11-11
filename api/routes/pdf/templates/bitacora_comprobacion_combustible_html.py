def bitacora_comprobacion_combustible_head(datosSql,numeroIdentificacion):
    print(datosSql)
    return f"""
        <div class="container">
                <div class="head">
                    <h3>BIT&Aacute;CORA DE COMPROBACI&Oacute;N DE COMBUSTIBLE</h3>
                </div>
                <div class="body">
                    <div class="first-table">
                        <table>
                            <tbody >
                                <tr>
                                    <td rowspan="6" style="width: 29%;font-size: 13px; text-align: center;" class="body">
                                    <img src='imagenes/logo_gob_1.png' style='width: 150px; padding-right:30px' />
                                    <img src='imagenes/pemex.png' style='width: 200px;' />
                                    </td>
                                    <td style="width: 70%;font-size: 13px;" class="body">
                                        <table style="border-width: 1px; border-style: solid; border-color: #000;">
                                            <tbody>
                                                <tr>
                                                    <td style="width: 22.8841%; font-size: 13px;" class="body">Estado:</td>
                                                    <td style="width: 38.8714%; font-size: 13px;">{datosSql.get('estado')}</td>
                                                    <td style="width: 30.0413%;font-size: 13px;" rowspan="3">Beneficiario:<br>{datosSql.get('desc_organizacion')}</td>
                                                </tr>
                                                <tr>
                                                    <td style="width: 22.8841%; font-size: 13px;">Municipio:</td>
                                                    <td style="width: 38.8714%; font-size: 13px;">{datosSql.get('municipio')}</td>
                                                </tr>
                                                <tr>
                                                    <td style="width: 22.8841%; font-size: 13px;">Acuerdo Pemex de donaci&oacute;n:</td>
                                                    <td style="width: 38.8714%; font-size: 13px;">{datosSql.get('acuerdo_contrato')}</td>
                                                </tr>
                                                <tr>
                                                    <td style="width: 69.632%;font-size: 13px;" colspan="3">Placas/ No. Identificaci&oacute;n/ Matr&iacute;cula:<br></td>
                                                </tr>
                                                <tr>
                                                    <td>
                                                        {numeroIdentificacion}
                                                    </td>
                                                </tr>
                                                <tr>
                                                    <td style="width: 22.8841%; font-size: 13px;" rowspan="2">Tipo de Combustible:</td>
                                                    <td style="width: 38.8714%; font-size: 13px;" rowspan="2">{datosSql.get('desc_producto')}</td>
                                                    <td style="width: 30.0413%;font-size: 13px;">Convenio de Coordinaci&oacute;n SEDENER y/o minuta de trabajo No:</td>
                                                </tr>
                                                <tr>
                                                    <td style="width: 29.9652%;font-size: 13px;">{datosSql.get('convenio_coordinacion')}<br></td>
                                                </tr>
                                            </tbody>
                                        </table>
                                    </td>                            
                                </tr>
                                </div>
                            </tbody>
                        </table>
                    </div><br>
                </div>
            </div>
        
"""

def html_bitacora_comprobacion_combustible(firmaElaboro,firmaReviso,dataTable):
    return f"""
    <!DOCTYPE html>
    <html lang="es">
    <body>
        <div class="footer">
            <table>
                <tbody>
                    <tr>
                        <td style="width: 41.6376%; text-align: center;"><br>{firmaElaboro}</td>
                        <td rowspan="2" style="width: 16.4344%;"><br></td>
                        <td style="text-align: center; width: 41.8517%;"><br>{firmaReviso}</td>
                    </tr>
                    <tr>
                        <td style="width: 41.6376%; font-size: 13px; text-align:center">FIRMA DEL USUARIO Y/O RESPONSABLE DE LA CARGA</td>
                        <td style="width: 41.8517%; font-size: 13px; text-align: center;">FIRMA DEL ENLACE DESIGNADO PARA COMPROBACI&Oacute;N DE LA DONACI&Oacute;N Y/O REPRESENTANTE DE LA UNIDAD ECONOMICA PESQUERA</td>
                    </tr>
                </tbody>
            </table>
        </div>
        {dataTable}
    </body>
</html>
"""

def table_bitacora_comprobacion_combustible(dataTable,totalLitros):
    return f"""
                    <table style="width: 100%;border-width: 1px; border-style: solid; border-color: #000;">
                        <tbody>
                            <tr>
                                <td style="width: 100%; text-align: center;"><strong>HOJA DE CONTROL POR UNIDAD, EMBARCACI&Oacute;N Y/O MAQUINARIA</strong></td>
                            </tr>
                        </tbody>
                    </table><br>
                    
                    <table style="width: 100%; border-width: 1px; border-style: solid; border-color: #000;">
                        <tbody style="border-width: 1px; border-style: solid; border-color: #000;">
                    <tr style="border-width: 1px; border-style: solid; border-color: #000;">
                        <td style="width: 8.2117%; font-size: 13px; text-align: center; border-width: 1px; border-style: solid; border-color: #000;"><strong>FECHA<br></strong></td>
                        <td style="width: 34.2625%; font-size: 13px; text-align: center;border-width: 1px; border-style: solid; border-color: #000;"><strong>NOMBRE DEL USUARIO Y/O RESPONSABLE<br></strong></td>
                        <td style="width: 15.331%; font-size: 13px; text-align: center; border-width: 1px; border-style: solid; border-color: #000;"><strong>KILOMETRAJE U HORAS DE TRABAJO</strong></td>
                        <td style="width: 15.5488%; font-size: 13px; text-align: center; border-width: 1px; border-style: solid; border-color: #000;"><strong>LITROS DE CARGA<br></strong></td>
                        <td style="width: 26.4953%; font-size: 13px; text-align: center; border-width: 1px; border-style: solid; border-color: #000;"><strong>DEPARTAMENTO, &Aacute;REA DE ADSCRIPCI&Oacute;N Y/O EQUIVALENTE<br></strong></td>
                    </tr>
                    <tr>
                        <td style="width: 42.5087%; font-size: 13px; text-align: center; border-width: 1px; border-style: solid; border-color: #000;" colspan="2"><strong>Kilometraje inicial:</strong></td>
                        <td style="width: 15.331%; font-size: 13px; text-align: center; border-width: 1px; border-style: solid; border-color: #000;"><strong>SIN DATO</strong></td>
                        <td style="width: 15.5488%; font-size: 13px; text-align: center; border-width: 1px; border-style: solid; border-color: #000;"><br></td>
                        <td style="width: 26.4953%; font-size: 13px; text-align: center; border-width: 1px; border-style: solid; border-color: #000;"><br></td>
                    </tr>

                    {dataTable}

                     <tr>
                        <td style="width: 42.5087%; font-size: 13px; text-align: center; border-width: 1px; border-style: solid; border-color: #000;" colspan="2"><strong>Kilometraje Final:</strong></td>
                        <td style="width: 15.331%; font-size: 13px; text-align: center; border-width: 1px; border-style: solid; border-color: #000;"><br></td>
                        <td style="width: 15.5488%; border-width: 1px; border-style: solid; border-color: #000;"><br></td>
                        <td style="width: 26.4953%; border-width: 1px; border-style: solid; border-color: #000;"><br></td>
                    </tr>
                    <tr>
                        <td style="width: 8.2117%; font-size: 13px; text-align: center; border-width: 1px; border-style: solid; border-color: #000;"><br></td>
                        <td style="width: 34.2625%; font-size: 13px; text-align: right; border-width: 1px; border-style: solid; border-color: #000;">SUBTOTAL:</td>
                        <td style="width: 15.331%; font-size: 13px; text-align: center;"><br></td>
                        <td style="width: 15.5488%; border-width: 1px; border-style: solid; border-color: #000;"><br></td>
                        <td style="width: 26.4953%; border-width: 1px; border-style: solid; border-color: #000;"><br></td>
                    </tr>
                    <tr>
                        <td style="width: 8.2117%; font-size: 13px; text-align: center; border-width: 1px; border-style: solid; border-color: #000;"><br></td>
                        <td style="width: 34.2625%; font-size: 13px; text-align: right; border-width: 1px; border-style: solid; border-color: #000;">TOTAL:</td>
                        <td style="width: 15.331%; font-size: 13px; text-align: center; border-width: 1px; border-style: solid; border-color: #000;"><br></td>
                        <td style="width: 15.5488%; border-width: 1px; border-style: solid; border-color: #000; text-align: center;">{totalLitros}</td>
                        <td style="width: 26.4953%; border-width: 1px; border-style: solid; border-color: #000;"><br></td>
                    </tr>
                    </tbody>
                    </table><br>  
                    <div style='page-break-after: always;'></div>
"""


def info_table(datosSql):
    return f"""
                    <tr>
                        <td style="width: 8.2117%; font-size: 13px; text-align: center; border-width: 1px; border-style: solid; border-color: #000;">{datosSql.get("fecha")}</td>
                        <td style="width: 34.2625%; font-size: 13px; text-align: center; border-width: 1px; border-style: solid; border-color: #000;">{datosSql.get("nombre_representante")}</td>
                        <td style="width: 15.331%; font-size: 13px; text-align: center; border-width: 1px; border-style: solid; border-color: #000;">"Sin Datos"</td>
                        <td style="width: 15.5488%; font-size: 13px; text-align: center; border-width: 1px; border-style: solid; border-color: #000;">{datosSql.get("litros_aplicacion")}</td>
                        <td style="width: 26.4953%; font-size: 13px; text-align: center; border-width: 1px; border-style: solid; border-color: #000;">{datosSql.get("desc_organizacion")}</td>
                    </tr>
    """