from fastmcp import FastMCP
import csv

mcp = FastMCP ('Gastos MCP')

@mcp.tool
def agregar_gastos(fecha: str, categoria: str, cantidad: float, metodo_de_pago: str):
    with open('gastos.csv', mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow([fecha, categoria, cantidad, metodo_de_pago])
    return f'Se ha agregado tu gasto de {cantidad} en la categoría {categoria} usando {metodo_de_pago}.'

@mcp.resource('resourse://gastos')
def datos_de_gastos():
    gastos_por_categoria = {}
    with open('gastos.csv', mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            categoria = row['categoria']
            cantidad = float(row['cantidad'])
            if categoria not in gastos_por_categoria:
                gastos_por_categoria[categoria] = 0
            gastos_por_categoria[categoria] += cantidad
    
    detalles = [{"categoria": categoria, "total": total} for categoria, total in gastos_por_categoria.items()]
    return {"detalles": detalles}

@mcp.prompt
def prompt_agregar_gasto():
    return 'Usa la herramienta agregar_gasto para agregar este gasto con '

def main():
    print("Hello from mcp-firt!")


if __name__ == "__main__":
    mcp.run()
