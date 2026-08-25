def suma(nro1, nro2):
  return nro1+nro2
def resta(nro1, nro2):
  return nro1-nro2
def multiplica(nro1, nro2):
  return nro1*nro2
def divide(nro1, nro2):
  try:
    return nro1/nro2
  except ZeroDivisionError:
    return "No se puede dividir entre cero."
def potencia(nro1, nro2):
  return nro1**nro2
def redondeo(nro1):
  return round(nro1)