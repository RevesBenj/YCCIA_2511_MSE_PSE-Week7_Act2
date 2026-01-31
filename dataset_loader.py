def load_txt_dataset(file_path: str, delimiter: str = ",") -> list[dict]:
    """
     explanation:
    - read txt file line by line
    - First line is header (column names)
    - Other lines are data values
    - Convert into list of dict so exporter can work same for csv/json/xml
    """

    with open(file_path, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f.readlines() if line.strip()]

    if not lines:
        return []

    # Header row
    headers = [h.strip() for h in lines[0].split(delimiter)]

    data = []
    for line in lines[1:]:
        values = [v.strip() for v in line.split(delimiter)]

        # If row missing values, pad with empty
        while len(values) < len(headers):
            values.append("")

        # If row has extra values, cut it
        values = values[:len(headers)]

        row_dict = dict(zip(headers, values))
        data.append(row_dict)

    return data
