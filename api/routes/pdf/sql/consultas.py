def formato_comprobacion_combustible_fotografico_sql(id):
  return f"""
 select upper(e.desc_estado) estado,
  to_char(current_date, 'DD/MM/YYYY') fechaReporte,
  upper(con.nombre_donatario) donatario,
to_char(con.fecha_firma_contrato, 'DD/MM/YYYY') fechaContrato,
upper(con.acuerdo_contrato) acuerdoAutorizacion,
upper(con.ficha_autorizacion) fichaAutorizacion,
    upper(uo.numero_identificacion) numeroEmbarcacion,
    doc.documento,
    upper(uo.nombre_unidad) nombreEmbarcacion,
    upper(o.nombre_representante) firmaReviso,
    upper(o.cargo_representante) cargoReviso,
    fun_get_declara_reporte(4) declaracion
   FROM  organizaciones_contratos oc 
     left join contratos con on con.id_contrato = oc.id_contrato
     left join organizaciones o on o.id_organizacion = oc.id_organizacion
     left join unidades_organizaciones uo on uo.id_organizacion = o.id_organizacion 
     inner join unidades_organizaciones_contratos uoc on uoc.id_unidad_organizacion  = uo.id_unidad_organizacion
     left join municipio m on m.id_municipio = o.id_municipio
     left join estados e on e.id_estado = m.id_estado
     left join (
     select uoco.id_organizacion_contrato, uoco.id_unidad_organizacion,
  uocdoc.ruta_documento||'/'||uocdoc.nombre_documento documento
   FROM unidades_organizaciones_contratos_documentos uocdoc
     join unidades_organizaciones_contratos uoco on uoco.id_unidad_organizacion_contrato = uocdoc.id_unidad_organizacion_contrato
     where uoco.id_estatus = 10 
       and uocdoc.id_estatus = 10 
     ) doc on doc.id_organizacion_contrato = oc.id_organizacion_contrato 
     and doc.id_unidad_organizacion = uo.id_unidad_organizacion
     where 
   oc.id_estatus = 10 and 
   uo.id_estatus = 8 and 
   uoc.id_estatus = 10 and
   oc.id_organizacion_contrato = {id};
  """
def formato_comprobacion_combustible_sql(id):
  return f"""
    
select upper(e.desc_estado) estado
  , to_char(current_date, 'DD/MM/YYYY') fechaReporte
  , upper(con.nombre_donatario) donatario
, to_char(con.fecha_firma_contrato, 'DD/MM/YYYY') fechaContrato
, upper(con.acuerdo_contrato) acuerdoAutorizacion
, upper(con.ficha_autorizacion) fichaAutorizacion
, upper(o.desc_organizacion) secretariaDirDepEqui
, uno.cantidadVehGasolina
, doo.cantidadLitrosGasolina
, uno.cantidadVehDiesel
, doo.cantidadLitrosDiesel 
, upper(o.nombre_representante) firmaReviso
    , upper(o.cargo_representante) cargoReviso
    , fun_get_declara_reporte(2) declaracion
 
from organizaciones_contratos oc
left join contratos con on con.id_contrato = oc.id_contrato
left join organizaciones o on o.id_organizacion = oc.id_organizacion
    left join (SELECT uo.id_organizacion
              , sum(case when uo.id_producto = 1 then 1 else 0 end) cantidadVehGasolina
              , sum(case when uo.id_producto = 2 then 1 else 0 end) cantidadVehDiesel
FROM public.unidades_organizaciones uo
    left join unidades_organizaciones_contratos uoc on uoc.id_unidad_organizacion = uo.id_unidad_organizacion 
where uo.id_estatus = 8 and uoc.id_estatus = 10 
group by uo.id_organizacion) uno on uno.id_organizacion = o.id_organizacion 
left join (
select docg.id_organizacion_contrato, SUM(case when catp.id_producto = 1 then docg.litros_autorizados else 0 end) cantidadLitrosGasolina
, SUM(case when catp.id_producto = 2 then docg.litros_autorizados else 0 end) cantidadLitrosDiesel 
 
from distribuciones_organizaciones_contratos docg
left join contratos_productos conp on conp.id_contrato_producto  = docg.id_contrato_producto 
left join cat_productos catp on catp.id_producto = conp.id_producto 
where docg.id_estatus = 10 
group by docg.id_organizacion_contrato
) doo  on doo.id_organizacion_contrato = oc.id_organizacion_contrato
left join municipio m on m.id_municipio = o.id_municipio
    left join estados e on e.id_estado = m.id_estado
 
where oc.id_organizacion_contrato = {id}
    
  """
def formato_reporte_reconocimiento_pemex_sql(id):
  return f"""
select oc.id_organizacion_contrato,
    upper(e.desc_estado) estado,
  to_char(current_date, 'DD/MM/YYYY') fechaReporte,
  upper(con.nombre_donatario) donatario,
to_char(con.fecha_firma_contrato, 'DD/MM/YYYY') fechaContrato,
upper(con.acuerdo_contrato) acuerdoAutorizacion,
upper(con.ficha_autorizacion) fichaAutorizacion,
    val.foto,
    upper(o.nombre_representante) firmaReviso,
    upper(o.cargo_representante) cargoReviso,
    fun_get_declara_reporte(4) declaracion
   from  organizaciones_contratos oc 
     left join contratos con on con.id_contrato = oc.id_contrato
     left join organizaciones o on o.id_organizacion = oc.id_organizacion
     left join municipio m on m.id_municipio = o.id_municipio
     left join estados e on e.id_estado = m.id_estado
     left join (select ocv.id_organizacion_contrato, ocvd.ruta_documento || ocvd.nombre_documento foto 
    from organizaciones_contratos_vales_documentos ocvd 
    left join organizaciones_contratos_vales ocv on ocv.id_organizacion_contrato_vale = ocvd.id_organizacion_contrato_vale 
    where ocv.id_estatus = 1 and ocvd.id_estatus = 1
    and ocvd.id_documento in (15,16) ) val on val.id_organizacion_contrato = oc.id_organizacion_contrato
    where  oc.id_organizacion_contrato = {id};
    """

def Bitacora_comprobacion_combustible_sql(id,fecha_inicio,fecha_fin):
  return f"""
  select o.desc_organizacion, m.municipio, 
  e.desc_estado estado, 
  uo.numero_identificacion, uo.nombre_unidad, o.nombre_representante,
  c.acuerdo_contrato, 'N/A' convenio_coordinacion,
  pr.desc_producto, to_char(uoa.fecha_aplicacion,'dd/mm/yyyy') fecha, 
  uoa.litros_aplicacion 
  from unidades_organizaciones_aplicaciones uoa,
  unidades_organizaciones_contratos uoc,
  unidades_organizaciones uo,
  organizaciones_contratos oc,
  organizaciones o,
  municipio m,
  contratos c,
  contratos_productos cp,
  cat_productos pr,
  estados e
  where uoa.id_unidad_organizacion_contrato = uoc.id_unidad_organizacion_contrato 
  and m.id_estado = e.id_estado
  and uoc.id_unidad_organizacion = uo.id_unidad_organizacion 
  and uoc.id_organizacion_contrato = oc.id_organizacion_contrato 
  and oc.id_organizacion = o.id_organizacion 
  and o.id_municipio = m.id_municipio 
  and oc.id_contrato = c.id_contrato 
  and uoa.id_contrato_producto = cp.id_contrato_producto 
  and cp.id_producto = pr.id_producto 
  and uoc.id_estatus =10
  and oc.id_organizacion_contrato = {id}
  and uoa.fecha_aplicacion between to_date('{fecha_inicio}','dd/mm/yyyy') and to_date('{fecha_fin}','dd/mm/yyyy')
"""
def Bitacora_comprobacion_combustible_sql_fecha(id):
  return f"""
select to_char(fecha_periodo_inicio,'dd/mm/yyyy') fecha_inicio, 
to_char(fecha_periodo_termino,'dd/mm/yyyy') fecha_termino, etiqueta_periodo 
from cat_periodos x
where id_periodo = {id}
"""
def parque_vehicular_sql(id,periodo):
  return f"""
select upper(e.desc_estado) estado
  , to_char(current_date, 'DD/MM/YYYY') fechaReporte
  , upper(m.municipio) municipio
  , fun_get_etiqueta_periodo_reporte({periodo}) numReporte
  , upper(con.nombre_donatario) donatario
, to_char(con.fecha_firma_contrato, 'DD/MM/YYYY') fechaContrato
, upper(con.acuerdo_contrato) acuerdoAutorizacion
, upper(con.ficha_autorizacion) fichaAutorizacion
, upper(o.desc_organizacion) secretariaDirDepEqui
, COALESCE(canp.cantidadLitrosGasolina,0) cantidadLitrosGasolinaAut
, COALESCE(canp.cantidadLitrosDiesel,0) cantidadLitrosDieselAut
, COALESCE(aplu.cantidadLitrosGasolinaRet,0) cantidadLitrosGasolinaRet
, COALESCE(aplu.cantidadLitrosDieselRet,0) cantidadLitrosDieselRet
, upper(uo.numero_identificacion) numero_identificacion
, upper(uo.marca_motor) marca_motor
, upper(uo.tipo_motor) tipo_motor
, upper(uo.anio_motor || ' / ' || catpu.desc_producto) desc_producto
, upper(o.nombre_representante) firmaReviso
    , upper(o.cargo_representante) cargoReviso
from organizaciones_contratos oc 
left join contratos con on con.id_contrato = oc.id_contrato
left join organizaciones o on o.id_organizacion = oc.id_organizacion
    left join unidades_organizaciones uo on uo.id_organizacion = o.id_organizacion 
    left join unidades_organizaciones_contratos uoc on uoc.id_unidad_organizacion = uo.id_unidad_organizacion 
    left join cat_productos catpu on catpu.id_producto = uo.id_producto
    left join ( select docgi.id_organizacion_contrato
    , SUM(case when catp.id_producto = 1 then docgi.litros_autorizados else 0 end) cantidadLitrosGasolina
    , SUM(case when catp.id_producto = 2 then docgi.litros_autorizados else 0 end) cantidadLitrosDiesel 
from distribuciones_organizaciones_contratos docgi
left join contratos_productos conpi on conpi.id_contrato_producto  = docgi.id_contrato_producto 
left join cat_productos catp on catp.id_producto = conpi.id_producto 
  where  docgi.id_estatus = 10  
  group by docgi.id_organizacion_contrato
  ) canp on canp.id_organizacion_contrato = oc.id_organizacion_contrato
left join ( SELECT uoac.id_organizacion_contrato
    , SUM(case when catp.id_producto = 1 then uoap.litros_aplicacion else 0 end) cantidadLitrosGasolinaRet
    , SUM(case when catp.id_producto = 2 then uoap.litros_aplicacion else 0 end) cantidadLitrosDieselRet 
FROM public.unidades_organizaciones_aplicaciones uoap
left join  unidades_organizaciones_contratos uoac on uoac.id_unidad_organizacion_contrato = uoap.id_unidad_organizacion_contrato 
left join contratos_productos conpi on conpi.id_contrato_producto  = uoap.id_contrato_producto 
left join cat_productos catp on catp.id_producto = conpi.id_producto 
  where  uoac.id_estatus = 10  and uoap.id_estatus = 10
  group by uoac.id_organizacion_contrato
) aplu on aplu.id_organizacion_contrato = oc.id_organizacion_contrato
    left join municipio m on m.id_municipio = o.id_municipio
    left join estados e on e.id_estado = m.id_estado
where uoc.id_estatus = 10 
  and uo.id_estatus = 8 
  and oc.id_organizacion_contrato = {id};
  """

def seguimiento_trimestral_sql(id):
  return f"""select oc.id_organizacion_contrato,
    upper(e.desc_estado) estado,
  to_char(current_date, 'DD/MM/YYYY') fechaReporte,
  upper(con.nombre_donatario) donatario,
fun_get_etiqueta_periodo_reporte(38) numReporte, 
upper(con.acuerdo_contrato) acuerdoAutorizacion,
upper(con.ficha_autorizacion) fichaAutorizacion,
to_char(con.fecha_firma_contrato, 'DD/MM/YYYY') fechaContrato,
    aut.producto,
aut.prodAutorizado,
apli.retAcum,
apli.retAcum apliAcum,
    upper(o.nombre_representante) firmaReviso,
    upper(o.cargo_representante) cargoReviso,
    fun_get_declara_reporte(4) declaracion
    
   from  organizaciones_contratos oc 
     left join contratos con on con.id_contrato = oc.id_contrato
     left join contratos_productos conpi on conpi.id_contrato  = con.id_contrato 
     left join organizaciones o on o.id_organizacion = oc.id_organizacion
     left join municipio m on m.id_municipio = o.id_municipio
     left join estados e on e.id_estado = m.id_estado
     left join (
     select docg.id_organizacion_contrato,
     docg.id_contrato_producto,
catp.desc_producto producto,
      sum(docg.litros_autorizados) prodAutorizado
from distribuciones_organizaciones_contratos docg
left join contratos_productos conp on conp.id_contrato_producto  = docg.id_contrato_producto 
left join cat_productos catp on catp.id_producto = conp.id_producto 
where docg.id_estatus = 10 
group by docg.id_organizacion_contrato,
docg.id_contrato_producto,
catp.desc_producto
     ) aut on aut.id_organizacion_contrato = oc.id_organizacion_contrato and aut.id_contrato_producto  = conpi.id_contrato_producto 
     left join (
          SELECT uoac.id_organizacion_contrato,
            uoap.id_contrato_producto,
      catp.desc_producto producto,
      sum(uoap.litros_aplicacion ) retAcum
 
FROM public.unidades_organizaciones_aplicaciones uoap
left join  unidades_organizaciones_contratos uoac on uoac.id_unidad_organizacion_contrato = uoap.id_unidad_organizacion_contrato 
left join contratos_productos conpi on conpi.id_contrato_producto  = uoap.id_contrato_producto 
left join cat_productos catp on catp.id_producto = conpi.id_producto 
  where  uoac.id_estatus = 10  and uoap.id_estatus = 10
  group by uoac.id_organizacion_contrato, uoap.id_contrato_producto, catp.desc_producto
     
     ) apli on apli.id_organizacion_contrato = oc.id_organizacion_contrato and apli.id_contrato_producto  = conpi.id_contrato_producto 
     where  oc.id_organizacion_contrato = {id};
"""
