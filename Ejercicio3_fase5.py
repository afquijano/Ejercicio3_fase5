
#ejercicio 3 de la guia anexo 4, inventario de articulos con pedido de stock.
#Andres Felipe Quijano Santa
#grupo_213022A_2201
#Ingenieria de sistemas
#Autoria propia

#matriz de inventario en blanco, se llenara con los datos ingresados por el usuario.
matriz_inv=[ ] 
#se inicializa la variable st_min para ser usada por la funcion pedido.
st_min = 0

#Funcion para calcular el pedido de stock y compara  stock actual y el minimo.
def pedido ():
    if stock<st_min:
       req = st_min-stock
    else:
        req = 0
    return req

print("Registro de Inventario (5 artículos) \n")
print("-" * 35)  
#ciclo for para recorrer un pedido de 5 articulos 
for i in range(5):
#se solicitan datos que haran parte de la matriz.
    codigo=input(f"Codigo del artículo {i+1}:   ")
    nombre=input(f"Nombre del artículo {i+1}:   ")
    stock = int(input(f"Valor del inventario de {nombre}:   "))
    st_min = int(input("Ingrese el stock mínimo requerido para los artículos:   "))
#se adicionan los datos a la matriz, se adiciona tambien la funcion pedido con indice negativo, para ser ubicado en el ultimo puesto.
    fila = [codigo,nombre, stock, st_min]
    matriz_inv.append(fila)
    matriz_inv[-1].append(pedido())

print("\nMatriz general:")
print("-" * 35)  
print("[codigo, Nombre, stock actual, stock mínimo, Stock requerido]")
#El segundo condicional recorre el total de la matriz y muestra la solicitud requerida en el ejercicio.
for articulo in matriz_inv:
    print(articulo)

