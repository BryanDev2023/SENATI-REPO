// Subproceso para cargar la "Base de Datos" sin ensuciar el codigo principal
SubProceso InicializarInventario(productos Por Referencia, precios Por Referencia, stock Por Referencia)
    productos[1] <- "camiseta"
    precios[1]   <- 10.99
    stock[1]     <- 25
    
    productos[2] <- "pantalon"
    precios[2]   <- 29.99
    stock[2]     <- 15
FinSubProceso

Algoritmo TiendaOnlineSimplificada
    // 1. Definición de Arreglos (Base de Datos Estatica)
    Dimension productos[2], precios[2], stock[2]
    InicializarInventario(productos, precios, stock)
    
    // 2. Variables de control
    Definir prod_buscado, seguir Como Cadena
    Definir cant_deseada, i, indice_encontrado Como Entero
    Definir existe_prod Como Logico
    seguir <- "s"
    
    Escribir "============================="
    Escribir "    BIENVENIDO A LA TIENDA   "
    Escribir "============================="
    
    Mientras seguir = "s" Hacer
        Escribir ""
        Escribir "CATÁLOGO:"
        Para i <- 1 Hasta 2 Hacer
            Escribir "- ", productos[i], " (S/. ", precios[i], ") | Stock: ", stock[i]
        FinPara
        
        // 3. Proceso de Compra Directa
        Escribir ""
        Escribir "Ingrese el nombre del producto que desea comprar:"
        Leer prod_buscado
        prod_buscado <- Minusculas(prod_buscado)
        
        // Buscar el producto en el arreglo
        existe_prod <- Falso
        Para i <- 1 Hasta 2 Hacer
            Si prod_buscado = productos[i] Entonces
                existe_prod <- Verdadero
                indice_encontrado <- i
            FinSi
        FinPara
        
        Si existe_prod Entonces
            Escribir "Cantidad que desea llevar de ", productos[indice_encontrado], ":"
            Leer cant_deseada
            
            // Validar Stock
            Si cant_deseada <= stock[indice_encontrado] Entonces
                Definir total Como Real
                total <- precios[indice_encontrado] * cant_deseada
                stock[indice_encontrado] <- stock[indice_encontrado] - cant_deseada
                
                Escribir "-------------------------------------------"
                Escribir "VENTA EXITOSA: ", cant_deseada, " ", productos[indice_encontrado], "(s)"
                Escribir "TOTAL A PAGAR: S/. ", total
                Escribir "-------------------------------------------"
            Sino
                Escribir "ERROR: Solo quedan ", stock[indice_encontrado], " unidades."
            FinSi
        Sino
            Escribir "ERROR: El producto", prod_buscado, " no existe."
        FinSi
        
        Escribir ""
        Escribir "¿Desea realizar otra compra? (s/n)"
        Leer seguir
        seguir <- Minusculas(seguir)
    FinMientras
    
    Escribir "Gracias por comprar. ¡Vuelva pronto!"
FinAlgoritmo