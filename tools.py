# Definición de la herramienta que el agente de Claude puede utilizar
TOOLS = [
    {
        "name": "calcular_costo_receta",
        "description": "Calcula el costo total de una receta en pesos colombianos basándose en los ingredientes, cantidades y número de porciones.",
        "input_schema": {
            "type": "object",
            "properties": {
                "nombre_receta": {"type": "string", "description": "Nombre del plato (ej. Chorizos con arepa)"},
                "ingredientes": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "nombre": {"type": "string", "description": "Nombre del ingrediente que está en la base de datos"},
                            "cantidad": {"type": "number", "description": "Cantidad exacta o unidades necesarias"}
                        },
                        "required": ["nombre", "cantidad"]
                    }
                },
                "porciones": {"type": "number", "description": "Número de platos o porciones que rinde esta preparación"}
            },
            "required": ["nombre_receta", "ingredientes", "porciones"]
        }
    }
]