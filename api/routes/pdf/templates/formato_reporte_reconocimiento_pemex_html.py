def formato_reporte_reconocimiento_pemex_html(datosSql,datosTabla):
    print("datosSql en formato_reporte_reconocimiento_pemex_html:",datosSql)
    return f"""
<!DOCTYPE html>
<html lang='en'>
<body>

  <div class='header' style='position: running(header); width: 100%; margin: 0; padding: 0;'>
  
  <div style='padding-left:20px; padding-top:30px;'>
    <img src='imagenes/pemex.png' style='height: 40px; width: 100px; opacity: 0.5;' />
  </div>

  <div style='text-align: center;'>
    <h2 style='font-weight: bold;'>FORMATO REPORTE DE COMPROBACIÓN DE COMBUSTIBLES (FRCC)</h2>
    <h2 style='margin: 5px;'>(RECONOCIMIENTO A PEMEX)</h2>
  </div>
  
    <div class='container' style='width: 100%; margin: 0; padding: 0; border: 1px; border: 1px solid black'>
        <table style='width: 100%; border: 1px solid black; border-collapse: collapse;'>
          <tr>
            <td rowspan='4'>
              <div class='divContainer' style='border:0px solid; text-align:center; padding-left:50px; padding-right:50px;'>
                <img src='imagenes/logo_gob_1.png' style='width: 150px;' />
              </div>
            </td>
            <td class='green' style='border: 1px solid black; padding-left: 5px; text-align: left; font-size: 15px; height:40px'>ESTADO: <span>{datosSql.get("estado")}</span></td>
            <td class='green' style='border: 1px solid black; padding-left: 5px; text-align: left; font-size: 15px; height:40px'>FECHA DE REPORTE: <span>{datosSql.get("fechaReporte")}</span></td>
          </tr>
          <tr>
            <td class='green' style='border: 1px solid black; padding-left: 5px; text-align: left; font-size: 15px; height:40px'>DONATARIO: <span>{datosSql.get("donatario")}</span></td>
            <td class='green' style='border: 1px solid black; padding-left: 5px; text-align: left; font-size: 15px; height:40px'>FECHA DE CONTRATO: <span>{datosSql.get("fechaContrato")}</span></td>
          </tr>
          <tr>
            <td class='green' style='border: 1px solid black; padding-left: 5px; text-align: left; font-size: 15px; height:40px'>ACUERDO DE AUTORIZACIÓN: <span>{datosSql.get("acuerdoAutorizacion")}</span></td>
            <td class='green' style='border: 1px solid black; padding-left: 5px; text-align: left; font-size: 15px; height:40px'>FICHA DE AUTORIZACIÓN: <span>{datosSql.get("fichaAutorizacion")}</span></td>
          </tr>
        </table>
    </div>
  </div>

  
<div class='footer' style='padding-left: 5px; padding-right: 5px'>
    <table style='border: 1px solid black; font-size: 14px;'>
        <tr style='border: 1px solid black;'>
            <td style='border: 1px solid black; width:100px; padding-left:10px; font-weight: bolder;'>NOMBRE:</td>
            <td style='border: 1px solid black; width:1000px; padding-left:10px'>{datosSql.get("firmaReviso")}</td>

        </tr>
        <tr style='border: 1px solid black; '>
            <td style='border: 1px solid black; width:100px; padding-left:10px; font-weight: bolder;'> CARGO: </td>
            <td style='border: 1px solid black; width:1000px; padding-left:10px'>{datosSql.get("cargoreviso")}</td>
        </tr >
       <table>
        <tr style='border: 1px solid black;'>
            <td style='border: 1px solid black; width:900px; height:100px'>
            <h4>{datosSql.get("declaracion")} </h4>
            </td>
            <td style='border: 1px solid black; width:500px; height:100px; text-align: center; vertical-align: bottom; font-weight: bolder;'>FIRMA Y SELLO </td>
        </tr>
      </table>
    </table>
</div>
  {datosTabla}
</body>
</html>

    """


def table_reporte_reconocimiento_pemex(datosSql):
    datosSql.get("documento","")
    return f"""
  <div class='second-table' style='padding-left: 5px; padding-right: 5px; margin-top: 20px;'>
            <table style='width: 100%; border: 1px solid black; border-collapse: collapse; text-align:center;'>
                <tbody>
                    
                    <tr>
                        <td style='height: 288px;>
                            <div class='divContainer' style='border:0px solid; padding-left:10px; padding-bottom: 0px; padding-top: 0px;'>  
                              <img src='/sedener/{datosSql.get("imagen1")}' style='width: 400px; height:250px' />
                              <img src='/sedener/{datosSql.get("imagen2")}' style='width: 400px; height:250px' />
                            </div>
                        </td>
                    </tr>
                    <tr>
                        <td class='td_center' style='font-weight: bold;'>{datosSql.get("nombreembarcacion","")}</td>
                    </tr>
            </tbody>
        </table>
  </div>
<div style='page-break-after: always;'></div>
"""