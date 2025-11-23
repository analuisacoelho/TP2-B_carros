import xmlrpc.client
import os

def main():
    SERVER_URL = "http://localhost:9000/RPC2"
    print("A ligar ao servidor RPC...")
    proxy = xmlrpc.client.ServerProxy(SERVER_URL)
    print("Ligado.\n")

    # No servidor, o CSV_PATH já deve ser "data/car_prices.csv"
    # e o XML_PATH "data/car_prices.xml"
    print("A converter CSV → XML no servidor...")
    result = proxy.convert_csv()
    print(result)

    print("\nConsulta de teste:")
    # Se no csvToXml cada linha foi convertida em <car>...</car>
    query = "//register"
    results = proxy.query_xpath(query)

    print(f"\nResultados para `{query}` ({len(results)}):")
    for i, r in enumerate(results, 1):
        print(f"  {i}. {r}")

    # Loop para queries manuais
    while True:
        xp = input("XPath> ")
        if xp.lower() in ("sair", "exit", "quit"):
            break
        results = proxy.query_xpath(xp)
        print(f"Resultados ({len(results)}):")
        for r in results:
            print(" -", r)

if __name__ == "__main__":
    main()
