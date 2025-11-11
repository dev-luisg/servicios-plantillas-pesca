FORMATO_REPORTE_RECONOCIMIENTO_PEMEX_CSS="""
@page {
  size: A4 landscape;
  margin-top: 280px;
  margin-bottom: 200px;
  @top-center { content: element(header); }
  @bottom-center { content: element(footer); }
}
.header {
  position: running(header);
  width: 100%;
}
table {
  border-collapse: collapse;
}
.footer {
  position: running(footer);
  margin: 0px;
  padding: 0px;
}
body {
  font-family: Arial, sans-serif;
  font-size: 13px;
  margin: 0px;
  padding: 0px;
}
.container {
  width: 100%;
  border-width: 1px;
  border-style: solid;
}
.head {
  text-align: center;
}
.firstTable {
  border: 1px solid black;
}
.green {
  background-color: #849f50;
  color: white;
}


"""