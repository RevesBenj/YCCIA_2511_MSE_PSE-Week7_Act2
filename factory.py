from exporters import CSVExporter, JSONExporter, XMLExporter


# FACTORY:
# This class decide what exporter to create
# no need know new CSVExporter() etc
class ExporterFactory:

    @staticmethod
    def get_exporter(export_type: str):
        export_type = export_type.lower().strip()

        if export_type == "csv":
            return CSVExporter()

        if export_type == "json":
            return JSONExporter()

        if export_type == "xml":
            return XMLExporter()

        # If user type wrong format, we stop with clear error
        raise ValueError("Invalid export type. Choose: csv / json / xml")
