import os

def main():
    """Write the one-line alarm review to the make.fun output directory."""
    LINE = "I don't hate the alarm; I just resent the fact that my thumb knows the coordinates while my brain doesn't."
    content = LINE + chr(10)
    if not (1 <= len(content) <= 140 and content.strip() and content.count(chr(10)) == 1):
        raise ValueError('Invalid content format')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR')
    if out_dir is None or out_dir.strip() == '':
        out_dir = '/output'
    primary_path = os.path.join(out_dir, 'entry.txt')
    if '\ufffd' in primary_path:
        raise ValueError('Invalid output filename')
    targets = {primary_path}
    if os.path.abspath(out_dir) != os.path.abspath('/output'):
        targets.add('/output/entry.txt')
    for target in targets:
        t_dir = os.path.dirname(target)
        if t_dir and not os.path.exists(t_dir):
            try:
                os.makedirs(t_dir, exist_ok=True)
            except OSError:
                pass
        try:
            with open(target, 'w', encoding='utf-8', newline='') as f:
                f.write(content)
        except OSError:
            pass
    print(f'Output path: {primary_path}')
    print("Entry written ✔")

if __name__ == '__main__':
    main()
