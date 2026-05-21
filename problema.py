
#Sneyder Monterrosa Quiroz
#213022_1
#Ingenieria Multimedia

inventario = [
    [110,"Lapiceros",5,50],
    [111,"Boligrafos",50,50],
    [112,"Cuadernos",20,100],
    [113,"Colores",70,60],
    [114,"Cartulina",30,100]]

def conteoInventario(stockActual,stockMinimo):
    if stockActual < stockMinimo:
        return stockMinimo-stockActual
    
    else: return 0  
        
print("ARTICULOS SOLICITADOS")  
print(" # ","Nombre    ","#Solicitados")
for articulo in inventario:
    codigo=articulo[0]
    nombre=articulo[1]
    stockActual=articulo[2]
    stockMinimo=articulo[3]
    cantidad = conteoInventario(stockActual,stockMinimo)

    print(codigo,nombre,"     ",cantidad)