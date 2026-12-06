import os

LINE = "One typo, 47 tabs, and I've narrowed it down: it's in one of them, and the other 46 are why I can't find it."

out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, 'entry.txt'), 'w', encoding='utf-8', newline='') as f:
    f.write(LINE[:200])
