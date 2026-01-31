from abc import ABC, abstractmethod
import csv
import json
import xml.etree.ElementTree as ET


# ABSTRACTION:
# make base exporter class.
# All exporter must follow same rule: export(data, output_file)
class Exporter(ABC):

    @abstractmethod
    def export(self, data: list[dict], output_file: str):
        pass


# CSV Exporter
class CSVExporter(Exporter):

    def export(self, data: list[dict], output_file: str):
        # If no data, just create empty file with no header
        if not data:
            open(output_file, "w", encoding="utf-8").close()
            return

        # Get header from first row keys
        headers = list(data[0].keys())

        # Write csv file
        with open(output_file, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
            writer.writerows(data)


# JSON Exporter
class JSONExporter(Exporter):

    def export(self, data: list[dict], output_file: str):
        # Save list of dict to json file
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)


# XML Exporter
class XMLExporter(Exporter):

    def export(self, data: list[dict], output_file: str):
        # Create root node
        root = ET.Element("dataset")

        # Each row become <record>
        for row in data:
            record = ET.SubElement(root, "record")
            for k, v in row.items():
                # Each field become xml tag
                field = ET.SubElement(record, k)
                field.text = str(v)

        tree = ET.ElementTree(root)
        tree.write(output_file, encoding="utf-8", xml_declaration=True)
