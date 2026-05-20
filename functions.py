import json
from database import PRECIOS_MERCADO, recetas_db

def calcular_costo_receta(nombre_receta, ingredientes, porciones):
    """
    Función que calcula de forma matemática el costo total, costo por porción 
    y sugiere un precio de venta para el emprendimiento.
    """
    costo_total = 0
    desglose = []
    
    for ing in ingredientes:
        nombre_ing = ing["nombre"].lower()
        cantidad = ing["cantidad"]
        
        # Busca el precio en database.py. Si no existe, asume un precio base de $3.000
        precio_unitario = PRECIOS_MERCADO.get(nombre_ing, 3000) 
        costo_ingrediente = precio_unitario * cantidad
        costo_total += costo_ingrediente
        
        desglose.append({
            "ingrediente": nombre_ing,
            "cantidad": cantidad,
            "costo": costo_ingrediente
        })
    
    # Calcular costos individuales
    costo_por_porcion = costo_total / porciones if porciones > 0 else 0
    
    # Sugerir un precio de venta con un margen del 40% de ganancia libre
    precio_venta_sugerido = costo_por_porcion / (1 - 0.40)
    
    resultado = {
        "nombre_receta": nombre_receta,
        "costo_total": round(costo_total, 2),
        "porciones": porciones,
        "costo_por_porcion": round(costo_por_porcion, 2),
        "precio_venta_sugerido": round(precio_venta_sugerido, 2),
        "desglose": desglose
    }
    
    # Agregar a la lista en memoria
    recetas_db.append(resultado)
    
    # Guardar automáticamente en el archivo recetas.json tal cual como el ejemplo del profesor
    with open("recetas.json", "w", encoding="utf-8") as f:
        json.dump(recetas_db, f, indent=4, ensure_ascii=False)
        
    return json.dumps(resultado, ensure_ascii=False)