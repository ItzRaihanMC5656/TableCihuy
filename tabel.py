def buatTabel(headers, body, padding=2):
    if len(body) < len(headers):
        return "Parameter Error!"
    if any(len(b) != len(body[0]) for b in body[:len(headers)]):
        return "Parameter Error!"
    data = []
    separated = []
    for i, h in enumerate(headers):
        nh = [str(h)]
        for b in body[i]:
            nh.append(str(b))
        data.append(nh)
    maxes = []
    for i, column in enumerate(data):
        maxes.insert(i, len(max(column, key=len)) + padding)
        for ir, row in enumerate(column):
            if i < 1:
                separated.insert(ir, [row])
                continue
            separated[ir].append(row)
    line = ""
    for i, sel in enumerate(maxes):
        line += "-" * sel
        if i < len(maxes) - 1:
            line += "+"
    formated = ""
    formated += "\n+" + line + "+\n"
    for i, row in enumerate(separated):
        formatedRow = ""
        for iS, sel in enumerate(row):
            pd = maxes[iS]
            if iS < 1:
                formatedRow += "|"
            formatedRow += f"{sel:^{pd}}"
            if iS < (len(row) - 1):
                formatedRow += "|"
            if iS == len(row) - 1:
                formatedRow += "|"
        formated += formatedRow
        if i < len(separated):
            formated += "\n+" + line + "+\n"

    return formated
    
            




if __name__ == "__main__":
    print(buatTabel(["Nama", "Peringkat", "Kelas"], [["Raihan", "Arfi", "Putu"], ["1", "2", "3"], ["X SIJA 2", "X SIJA 1", "X SIJA 3"]]))