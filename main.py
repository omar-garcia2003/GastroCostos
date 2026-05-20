from agent import run_gastro_agent

def menu():
    print("\n==============================================")
    print("🤖 BIENVENIDO A GASTROCOSTOS CON CLAUDE")
    print("==============================================")
    print("1. Ejecutar ejemplo automático (Costear Combo de Chorizos para San Pedro)")
    print("2. Hacer tu propia consulta de costos de comida")
    print("3. Salir")
    print("==============================================")
    
    opcion = input("\nSelecciona una opción (1, 2 o 3): ")
    
    if opcion == "1":
        pregunta = "Calcula los costos para vender 50 porciones. Cada porción lleva 1 chorizo y 1 arepa. Llámalo 'Combo San Pedro'."
        print(f"\nPregunta enviada automáticamente: {pregunta}")
        respuesta = run_gastro_agent(pregunta)
        print("\n🤖 RESPUESTA DEL AGENTE GASTROCOSTOS:")
        print(respuesta)
        
    elif opcion == "2":
        pregunta = input("\nEscribe detalladamente qué plato quieres costear y sus ingredientes: ")
        respuesta = run_gastro_agent(pregunta)
        print("\n🤖 RESPUESTA DEL AGENTE GASTROCOSTOS:")
        print(respuesta)
        
    elif opcion == "3":
        print("\n¡Hasta luego! Éxitos en tu emprendimiento.")
        
if __name__ == "__main__":
    menu()