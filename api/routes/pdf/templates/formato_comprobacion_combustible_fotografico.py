def html_formato_comprobacion_combustible_fotografico(datosSql,dinamicTable):
  return f"""
<!DOCTYPE html>
<html lang='en'>
<body>
  <div class='header' style='position: running(header); width: 100%; margin: 0; padding: 0;'>
    <div class='container' style='width: 100%; margin: 0; padding: 0; border-width: 1px; border-style: solid; border-color: #000;'>
      <div class='head'>
        <table class='transparente-table' style='width: 100%;'>
          <tbody>
            <tr>
              <td style='width: 10%;' rowspan='2'>
                <div class='divContainer' style='border:0px solid; padding-left:20px;'>
                  <img src='imagenes/pemex.png' style='width: 200px;' />
                </div>
              </td>
              <td style='width: 90%; text-align: center;'>
                <h2 style='font-weight: bold;'>FORMATO REPORTE DE COMPROBACIÓN DE COMBUSTIBLES (FRCC)</h2>
              </td>
            </tr>
            <tr>
              <td style='width: 90%; text-align: center;'>
                <h2>(REPORTE FOTOGRÁFICO)</h2>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
      <div>
        <table style='width: 100%; border: 1px solid black;'>
          <tr>
            <td rowspan='4'>
              <div class='divContainer' style='border:0px solid; text-align:center; padding-left:50px; padding-right:50px;'>
                <img src='imagenes/logo_gob_1.png' style='width: 150px;' />
              </div>
            </td>
            <td class='green' style='border: 1px solid black; padding-left: 5px; text-align: left; font-size: 16px; height:40px'>Estado: <span>{datosSql.get("estado","")}</span></td>
            <td class='green' style='border: 1px solid black; padding-left: 5px; text-align: left; font-size: 16px; height:40px'>Fecha de Reporte: <span>{datosSql.get("fechareporte","")}</span></td>
          </tr>
          <tr>
            <td class='green' style='border: 1px solid black; padding-left: 5px; text-align: left; font-size: 16px; height:40px'>Donatario: <span>{datosSql.get("donatario","")}</span></td>
            <td class='green' style='border: 1px solid black; padding-left: 5px; text-align: left; font-size: 16px; height:40px'>Fecha de Contrato: <span>{datosSql.get("fechacontrato","")}</span></td>
          </tr>
          <tr>
            <td class='green' style='border: 1px solid black; padding-left: 5px; text-align: left; font-size: 16px; height:40px'>Acuerdo de Autorización: <span>{datosSql.get("acuerdoautorizacion","")}</span></td>
            <td class='green' style='border: 1px solid black; padding-left: 5px; text-align: left; font-size: 16px; height:40px'>Ficha de Autorización: <span>{datosSql.get("fichaautorizacion","")}</span></td>
          </tr>
        </table>
      </div>
    </div>
  </div>

  
<div class='footer' style='position: running(footer);'>
    <table style=' border: 1px solid black; font-size: 14px; margin-top: 10px;'>
        <tr style='border: 1px solid black; '>
            <td style='border: 1px solid black; width:100px; padding-left:10px'>NOMBRE:</td>
            <td style='border: 1px solid black; width:1000px;padding-left:10px'>{datosSql.get("firmareviso","")}</td>

        </tr>
        <tr style='border: 1px solid black; '>
            <td style='border: 1px solid black; width:100px; padding-left:10px'> CARGO: </td>
            <td style='border: 1px solid black; width:1000px; padding-left:10px'>{datosSql.get("cargoreviso","")}</td>
        </tr >
       <table>
        <tr style='border: 1px solid black;'>
            <td style='border: 1px solid black; width:900px; height:100px'>
            <h4>{datosSql.get("declaracion","")}<</h4>
            </td>
            <td style='border: 1px solid black; width:500px; height:100px; text-align: center;   vertical-align: bottom;'>FIRMA Y SELLO </td>
        </tr>
      </table>
    </table>
    
</div>

  {dinamicTable}
</body>
</html>
"""

def table(datosSql):
  print("datosSql en table:",datosSql.get("documento",""))
  return f"""
<div class='second-table'>
            <table style='width: 100%; border: 1px solid black; border-collapse: collapse; text-align:center'>
                <tbody>
                    <tr>
                        <td class='td_center' style='font-weight: bold;'>{datosSql.get("numeroembarcacion","")}</td>
                    </tr>
                    <tr>
                        <td>
                            <div class='divContainer' style='border:0px solid;padding-left:10px; padding-bottom: 0px; padding-top: 0px;'>  
                                <img src='/sedener/{datosSql.get("documento","")}' style='width: 400px; height: 260px;' />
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
