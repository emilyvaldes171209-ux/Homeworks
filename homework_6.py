#JERCICIO para practicar los operdores logicos
#queremos determinar si una persona puede subirse a una montaña rusa
#para ellos, debe cumplir dos condisiones relacionadas con su altura:
#medir mas de 150cm y medir menos de 215 cm 
#el programa debe pedir la altura de la persona y mostrar si puede o no
#montar en la atraccion 

altura = float(input("introduce tu altura: "))
if altura > 150 and altura < 215:
    print("puedes subir a la montaña rusa")
else:
    print("no puedes subir a la montaña rusa")