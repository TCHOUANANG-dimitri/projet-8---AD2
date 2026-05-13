import json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

def read_nb(path, max_lines=12):
    nb = json.load(open(path, 'r', encoding='utf-8'))
    for i, c in enumerate(nb['cells']):
        ct = c['cell_type']
        src = ''.join(c['source'])
        lines = src.split('\n')
        preview = '\n'.join(lines[:max_lines])
        if len(lines) > max_lines:
            preview += f'\n... [{len(lines) - max_lines} more lines]'
        print(f'=== Cell {i+1} ({ct}) ===')
        print(preview)
        print()

if __name__ == '__main__':
    read_nb(sys.argv[1])
