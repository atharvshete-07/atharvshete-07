import glob

bg = '<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#1E3A8A"/><stop offset=".55" stop-color="#4338CA"/><stop offset="1" stop-color="#7E22CE"/></linearGradient>'

changes = [
    ('rx="16" fill="#05071A"/>', 'rx="16" fill="url(#bg)"/>'),
    ('<defs><pattern id="d"', '<defs>' + bg + '<pattern id="d"'),
    ('fill="#0D1230" fill-opacity=".85" stroke="#2F3D7A"', 'fill="#FFFFFF" fill-opacity=".10" stroke="#FFFFFF" stroke-opacity=".28"'),
    ('fill="#05071A"', 'fill="#312E81"'),
    ('070A18', '312E81'), ('#0D1433', '#1E2A78'), ('#2F4AA0', '#93C5FD'),
    ('#3D4C8F', '#A5B4FC'), ('#2A3566', '#818CF8'), ('8D9BC7', 'D6DEFF'),
    ('#AAB6E0', '#E0E7FF'), ('22E4FF', '67E8F9'), ('9B6CFF', 'F0ABFC'),
    ('#C3A6FF', '#F5D0FE'), ('#5C7CFF', '#FFFFFF'), ('#7B4DFF', '#E879F9'),
]

for name in glob.glob('assets/*.svg') + ['README.md']:
    text = open(name, encoding='utf-8').read()
    for old, new in changes:
        text = text.replace(old, new)
    open(name, 'w', encoding='utf-8').write(text)
    print('updated', name)
