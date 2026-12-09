"""Embed Public Sans and Fraunces (obfuscated, per ECMA-376) into a docx so the
template looks right on computers without those fonts."""
import os, sys, uuid, zipfile, re

FONTS = {
    'Public Sans': {'Regular': 'PublicSans-Regular.ttf', 'Bold': 'PublicSans-Bold.ttf',
                    'Italic': 'PublicSans-Italic.ttf', 'BoldItalic': 'PublicSans-BoldItalic.ttf'},
    'Fraunces': {'Bold': 'Fraunces-Bold.ttf'},
}
FONTDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts') + '/'
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'


def obfuscate(data, guid):
    key = bytes.fromhex(guid.strip('{}').replace('-', ''))[::-1]
    head = bytes(b ^ key[i % 16] for i, b in enumerate(data[:32]))
    return head + data[32:]


src, dst = sys.argv[1], sys.argv[2]
zin = zipfile.ZipFile(src)
files = {n: zin.read(n) for n in zin.namelist() if not n.endswith('/')}

rels, fonts_xml, n = [], [], 0
for fam, styles in FONTS.items():
    embeds = []
    for style, fn in styles.items():
        n += 1
        guid = '{' + str(uuid.uuid4()).upper() + '}'
        rid = f'rIdF{n}'
        part = f'fonts/font{n}.odttf'
        files['word/' + part] = obfuscate(open(FONTDIR + fn, 'rb').read(), guid)
        rels.append(f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/font" Target="{part}"/>')
        embeds.append(f'<w:embed{style} r:id="{rid}" w:fontKey="{guid}"/>')
    family = 'roman' if fam == 'Fraunces' else 'swiss'
    fonts_xml.append(f'<w:font w:name="{fam}"><w:charset w:val="00"/><w:family w:val="{family}"/><w:pitch w:val="variable"/>{"".join(embeds)}</w:font>')

ft = files['word/fontTable.xml'].decode()
if 'xmlns:r=' not in ft:
    ft = ft.replace('<w:fonts ', '<w:fonts xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" ', 1)
ft = re.sub(r'/>\s*$', '>' + ''.join(fonts_xml) + '</w:fonts>', ft) if ft.rstrip().endswith('/>') else ft.replace('</w:fonts>', ''.join(fonts_xml) + '</w:fonts>')
files['word/fontTable.xml'] = ft.encode()

fr = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">' + ''.join(rels) + '</Relationships>'
files['word/_rels/fontTable.xml.rels'] = fr.encode()

ct = files['[Content_Types].xml'].decode()
if 'Extension="odttf"' not in ct:
    ct = ct.replace('<Default ', '<Default Extension="odttf" ContentType="application/vnd.openxmlformats-officedocument.obfuscatedFont"/><Default ', 1)
files['[Content_Types].xml'] = ct.encode()

st = files['word/settings.xml'].decode()
st = st.replace('<w:displayBackgroundShape/>', '<w:displayBackgroundShape/><w:embedTrueTypeFonts/>', 1)
assert 'embedTrueTypeFonts' in st
files['word/settings.xml'] = st.encode()

with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as z:
    order = ['[Content_Types].xml'] + [k for k in files if k != '[Content_Types].xml']
    for k in order:
        z.writestr(k, files[k])
print('embedded', n, 'font files')
