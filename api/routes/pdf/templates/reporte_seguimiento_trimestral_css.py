REPORTE_SEGUIMIENTO_TRIMESTRAL="""
@page {
    size: A4 landscape;
    margin-top: 200px;
    margin-bottom: 200px;
    @top-center {
        content: element(header);
    }
    @bottom-center {
        content: element(footer);
    }
}

.second-table td{
    padding-left: 5px;
}

.header {
    position: running(header);
}

.footer {
    position: running(footer);
    width: 100%;
}

body {
    margin: 0;
    padding: 0;
    font-family: Arial, sans-serif;
    font-size: 13px;
}

.container {
    
    width: 100%;
}

.first-table,
.second-table,
.third-table {
    width: 100%;
}
.data{
    width:150px; !important
    
    }

table {
    width: 100%;
    border-collapse: collapse;
    
}

.head {
    text-align: center;
}

td {
    border: 1px solid black;
    height: 20px;
}

.green {
    background-color: #849f50;
    color: white;
    width: 200px;
    font-weight: bold;
}


.empty {
    height: 20px;
}

.firma {
    width: 200px;
}

.tableWidthPrincipal {
    width: 150px;
}
"""