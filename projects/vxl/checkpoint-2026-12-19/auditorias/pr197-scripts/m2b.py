import sys, json, re
sys.path.insert(0,'.'); sys.path.insert(0,'scripts')
import pymupdf, vistas_previas as vp
H = '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="400" height="200" viewBox="0 0 400 200">'
casos = {
 "text": '<text x="10" y="50">LEAKA</text>',
 "tspan": '<text x="10" y="50"><tspan>LEAKB</tspan></text>',
 "tspan sueltos": '<text x="10" y="50"><tspan>FRT</tspan><tspan x="60">_BEAM</tspan></text>',
 "title": '<title>LEAKC</title><rect width="10" height="10"/>',
 "desc": '<desc>LEAKD</desc><rect width="10" height="10"/>',
 "title en rect": '<rect width="10" height="10"><title>LEAKE</title></rect>',
 "attr aria": '<rect width="10" height="10" aria-label="LEAKF" data-x="LEAKG" id="LEAKH"/>',
 "text con CDATA": '<text x="10" y="50"><![CDATA[LEAKI]]></text>',
 "textPath": '<defs><path id="p" d="M10 50 L300 50"/></defs><text><textPath xlink:href="#p">LEAKJ</textPath></text>',
 "text entidades": '<text x="10" y="50">&#76;&#69;&#65;&#75;K</text>',
 "text MAYUSC tag": '<TEXT x="10" y="50">LEAKL</TEXT>',
 "text en defs+use": '<defs><text id="t" x="10" y="50">LEAKM</text></defs><use xlink:href="#t"/>',
 "text con saltos/atributo>": '<text x="10" y="50" data-a="a>b">LEAKN</text>',
 "text tag con ns": '<svg:text xmlns:svg="http://www.w3.org/2000/svg" x="10" y="50">LEAKO</svg:text>',
 "text en foreignObject": '<foreignObject x="0" y="0" width="300" height="100"><div xmlns="http://www.w3.org/1999/xhtml">LEAKP</div></foreignObject>',
 "style content": '<style>text::after{content:"LEAKQ"}</style><text x="10" y="50">a</text>',
 "text vacio+tspan multi": '<text x="10" y="50"><tspan>LE</tspan><tspan>AKR</tspan></text>',
 "image data": '<image width="100" height="50" xlink:href="data:image/svg+xml;utf8,&lt;svg xmlns=&quot;http://www.w3.org/2000/svg&quot;&gt;&lt;text y=&quot;20&quot;&gt;LEAKS&lt;/text&gt;&lt;/svg&gt;"/>',
 "texto en path (font as outlines)": '<path d="M0 0 L10 10"/>',
}
for k, body in casos.items():
    svg = H + body + "</svg>"
    try:
        doc = pymupdf.open(stream=svg.encode(), filetype="svg")
        pdf = pymupdf.open("pdf", doc.convert_to_pdf())
        render = pdf[0].get_text().strip().replace("\n", "|")
    except Exception as e:
        render = f"ERR {type(e).__name__}: {str(e)[:50]}"
    leido = vp._textos_del_svg(svg)
    print(f"{k:32} renderiza_texto={render!r:22} control_lee={leido}")
