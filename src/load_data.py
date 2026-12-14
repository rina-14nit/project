def read_rows(lines):
    if len(lines) == 0:
        return []

    headers = []
    for header in lines[0].rstrip().split(","):
        if header.strip():
            headers.append(header.strip())

    rows = []
    for line in lines[1:]:
        row = []
        for elem in line.rstrip().split(","):
            if elem.strip():
                row.append(elem.strip())
        if len(row) == len(headers):
            item = {}
            for i in range(len(headers)):
                item[headers[i]] = row[i]
            rows.append(item)

    return rows


def load_csv(filename):
    with open(filename, "r", encoding="utf-8") as file:
        lines = file.readlines()
    return read_rows(lines)