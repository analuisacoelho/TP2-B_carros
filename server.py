from xmlrpc.server import SimpleXMLRPCServer, SimpleXMLRPCRequestHandler
import os

import csvToXml
import Xpath

# Caminhos adaptados para o teu CSV
CSV_PATH = "data/car_prices_small.csv"
XML_PATH = "data/car_prices.xml"


class RequestHandler(SimpleXMLRPCRequestHandler):
    rpc_paths = ("/RPC2",)


class XMLRPCDataServer:

    def __init__(self):
        self.xml_tree = None

    # -----------------------------
    # Converter CSV → XML
    # -----------------------------
    def convert_csv(self):
        """Converte o CSV interno (car_prices.csv) para XML interno."""
        if not os.path.exists(CSV_PATH):
            return f"ERRO: CSV não encontrado no servidor: {CSV_PATH}"

        msg = csvToXml.convert_csv_to_xml(CSV_PATH, XML_PATH)
        self.xml_tree = Xpath.load_xml(XML_PATH)
        return msg

    # -----------------------------
    # Executar XPath
    # -----------------------------
    def query_xpath(self, expression: str):
        """Executa um XPath sobre o XML do servidor (car_prices.xml)."""
        if self.xml_tree is None:
            if not os.path.exists(XML_PATH):
                return ["ERRO: XML ainda não existe. Execute convert_csv() primeiro."]
            self.xml_tree = Xpath.load_xml(XML_PATH)

        try:
            results = Xpath.run_xpath(self.xml_tree, expression)
            return [Xpath.serialize_node(r) for r in results]
        except Exception as e:
            return [f"XPath error: {e}"]


def main():
    host = "0.0.0.0"
    port = 9000

    print(f"Servidor RPC disponível em http://{host}:{port}/RPC2")

    server = SimpleXMLRPCServer((host, port), requestHandler=RequestHandler, allow_none=True)
    rpc = XMLRPCDataServer()

    server.register_function(rpc.convert_csv, "convert_csv")
    server.register_function(rpc.query_xpath, "query_xpath")

    server.serve_forever()


if __name__ == "__main__":
    main()
