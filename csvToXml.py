import os
import csv
import xml.etree.ElementTree as ET


def ensure_parent_dir(path: str) -> None:
    parent = os.path.dirname(path)
    if parent and not os.path.exists(parent):
        os.makedirs(parent)


def create_register_element(row: dict) -> ET.Element:
    register = ET.Element("register")
    for field, value in row.items():
        elem = ET.SubElement(register, field)
        elem.text = value
    return register


def convert_csv_to_xml(csv_path: str, xml_path: str) -> str:
    ensure_parent_dir(xml_path)
    root = ET.Element("root")

    with open(csv_path, newline='', encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            root.append(create_register_element(row))

    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ", level=0)
    tree.write(xml_path, encoding="utf-8", xml_declaration=True)

    return f"XML criado com sucesso em: {xml_path}"
