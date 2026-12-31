#!/usr/bin/env python3
"""掃中文論文稿的句段形狀，列出可能難讀的句子。只讀檔、只印結果，結果只當線索。"""
import re, statistics as st, sys

def body(text):
    text = re.split(r'^#+\s*(?:參考文獻|References)\b', text, maxsplit=1, flags=re.M)[0]
    text = re.sub(r'```.*?```|\$\$.*?\$\$', '', text, flags=re.S)
    text = re.sub(r'!\[[^\]]*\]\([^)]*\)', '', text)
    out = []
    for p in re.split(r'\n\s*\n', text):
        p = p.strip()
        if not p or '\\\n' in p or re.match(r'#|\||>|\*\*(?:圖|表|關鍵詞)|\[\^', p):
            continue
        for item in re.split(r'\n(?=\s*(?:[-*]|\d+\.)\s)', p):
            out.append(re.sub(r'\s*\n\s*', '', item))
    return out

def sentences(p):
    return [s.strip(' *') for s in re.findall(r'[^。！？；]+[。！？；]?', p) if s.strip()]

def size(s):
    return len(re.sub(r'\[[\d, ]+\]|[\s*`]', '', s))

def main(path):
    paras = body(open(path, encoding='utf-8').read())
    sents = [s for p in paras for s in sentences(p)]
    if len(sents) < 5:
        sys.exit('正文太短，無法判讀')
    n = [size(s) for s in sents]
    print(f'段落 {len(paras)}，平均 {st.mean(map(size, paras)):.0f} 字')
    print(f'句子 {len(sents)}，平均 {st.mean(n):.0f} 字，80 字以上 {sum(x >= 80 for x in n) / len(n):.0%}，20 字以下 {sum(x <= 20 for x in n) / len(n):.0%}')
    num = r'(?<![A-Za-z\d.\-])\d+(?:\.\d+)?%?(?![A-Za-z\d])'
    checks = [
        ('一句四個以上數字', lambda s: len(re.findall(num, re.sub(r'\[[\d, ]+\]', '', s))) >= 4),
        ('50 字以上沒有「的」', lambda s: size(s) >= 50 and '的' not in s),
        ('甲減乙或正負號要換算', lambda s: re.search(r'[−+]\d', s) or re.search(r'\S減\S+為', s)),
        ('指代可能不明', lambda s: re.match(r'(?:其中)?(?:兩者|前者|後者|該)', s)),
    ]
    for name, f in checks:
        hit = [s for s in sents if f(s)]
        print(f'\n{name}：{len(hit)}')
        for s in hit[:12]:
            print('  -', s[:90] + ('…' if len(s) > 90 else ''))

if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('用法：shape.py 稿件.md')
    main(sys.argv[1])
