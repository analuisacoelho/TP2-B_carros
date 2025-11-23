from lxml import etree

def load_xml(xml_path: str) -> etree._ElementTree:
    return etree.parse(xml_path)

def run_xpath(tree: etree._ElementTree, expr: str):
    return tree.getroot().xpath(expr)

def serialize_node(node) -> str:
    if isinstance(node, etree._Element):
        return etree.tostring(node, pretty_print=True, encoding="unicode")
    return str(node)
