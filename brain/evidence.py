def read_lines(path):
    with open(path, encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def find_errors(lines):
    return [i for i, line in enumerate(lines) if " ERROR " in line]


def change_before(lines, index):
    words = ["deploy", "restart", "config", "rolled out"]
    for line in reversed(lines[:index]):
        if any(w in line.lower() for w in words):
            return line
    return None


if __name__ == "__main__":
    lines = read_lines("brain/sample.log")
    errors = find_errors(lines)
    first = errors[0]

    print("total errors:", len(errors))
    print("first error:", lines[first])
    print("change before it:", change_before(lines, first))