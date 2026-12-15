def emit(rows, written, write):
    for row in rows:
        if row["confirmed"] and row["id"] not in written:
            written.add(row["id"])
            write(row)
