FORMATO_COMPROBACION_COMBUSTIBLE_CSS="""
@page { 
    size: A4 landscape; 
    margin-top: 375px; 
    margin-bottom: 180px; 
    @top-center { 
        content: element(header); 
    } 
    @bottom-center { 
        content: element(footer); 
    } 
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
    border-width: 1px; 
    border-style: solid; 
    border-color: #000; 
    width: 100%; 
}

.first-table, 
.second-table, 
.third-table { 
    width: 100%; 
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

.valores {
    font-weight: bolder;
    text-align: center;
}

.valores2 {
    padding-left: 1px;
    font-weight: bolder;
}

.green { 
    background-color: #849f50; 
    color: white; 
    width: 200px; 
    font-weight: bolder;
    padding-left: 4px;
}

h2 { 
    text-align: center;
}

.empty { 
    height: 20px; 
}

.firma { 
    width: 200px; 
}

.tableWidthPrincipal { 
    width: 200px; 
}
"""