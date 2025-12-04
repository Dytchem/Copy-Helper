def getxyz(file_path, title="Geom"):
    """
    从XYZ文件中提取每个分子数据列表
    """
    with open(file_path, "r") as file:
        lines = file.readlines()

    atom_count = int(lines[0].strip())
    molecules = []
    i = 0

    while i < len(lines):
        line = lines[i].strip()

        if line.startswith(title):
            i += 1
            coordinates = []
            for j in range(atom_count):
                if i + j < len(lines):
                    atom_line = lines[i + j].strip()
                    if atom_line and not atom_line.startswith(title):
                        coordinates.append(atom_line)

            molecule_str = "\n".join(coordinates)
            molecules.append(molecule_str)
            i += atom_count
        else:
            i += 1

    return molecules


if __name__ == "__main__":
    molecules = getxyz("sample.xyz", "Geom")
    for idx, mol in enumerate(molecules):
        print(f"Molecule {idx + 1}:\n{mol}\n")
