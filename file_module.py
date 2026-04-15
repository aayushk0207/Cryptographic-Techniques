def read_file(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        return f.read()

def write_file(filename, data):
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(data)