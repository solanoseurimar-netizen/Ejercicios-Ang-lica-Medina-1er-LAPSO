edad=int(input("edad del estudiante:"))
promedio=float(input("promedio academico:"))
tarifa_base=40.00
if edad<18 or promedio>=16.0:
	descuento=tarifa_base*0.25
	monto_final=tarifa_base-descuento
	print(f"!Felicidades!  tienes un descuento del 25%.monto final{monto_final}")
else:
	print(f"no tienes descuento tienes que pagar.tarifa base{tarifa_base}")