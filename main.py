from factory import ExporterFactory
from dataset_loader import load_txt_dataset


def main():
    print("=== TXT Dataset Exporter (Factory Pattern) ===")

    # User input (runtime selection)
    export_type = input("Export format (csv/json/xml): ").lower().strip()

    # can change delimiter here depending on your txt file
    # E.g.: "," or "|" or "\t"
    delimiter = input( "Enter TXT delimiter (, | or tab). Press Enter to use default comma: ").strip()
    if delimiter == "":
        delimiter = ","

    input_file = "data.txt" #  input txt file

    # Load txt dataset into list of dict
    data = load_txt_dataset(input_file, delimiter)

    # Factory decide which exporter to create
    exporter = ExporterFactory.get_exporter(export_type)

    # Output file name auto based on type
    output_file = f"output.{export_type}"

    # Export the data
    exporter.export(data, output_file)

    print(f"Done! Exported {len(data)} records to: {output_file}")


if __name__ == "__main__":
    main()
