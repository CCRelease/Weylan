"""Generate the PDF and the web reading view from the same Markdown source."""
from __future__ import annotations

import argparse
from html import escape
from pathlib import Path
from shutil import copyfile
from urllib.parse import quote, urlsplit

from lxml import html
from markdown_it import MarkdownIt
from PIL import Image as Raster
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    Image, KeepTogether, ListFlowable, ListItem, LongTable, Paragraph, SimpleDocTemplate,
    Spacer, TableStyle, Preformatted,
)

ROOT = Path(__file__).resolve().parents[2]
KIT = ROOT / 'CoolCode' / 'Release'
PUBLIC = 'https://github.com/CCRelease/Weylan/blob/main/'
PRODUCTS = (
    'RepoSaver', 'ProjectZipper', 'SQLDbCopier', 'TransferFile', 'DALFactory',
    'AcronymAtlas', 'MDXViewer', 'CodexSwitch', 'SpeedTest', 'MultiModelAI', 'FullAPI',
)
ALLOWED = {
    'p', 'h1', 'h2', 'h3', 'h4', 'strong', 'em', 'code', 'pre', 'a', 'img',
    'ol', 'ul', 'li', 'blockquote', 'hr', 'br', 'table', 'thead', 'tbody', 'tr',
    'th', 'td', 'sub', 'sup', 'del', 's',
}
MARKDOWN = MarkdownIt('commonmark', {'html': True}).enable(['table', 'strikethrough'])
INK = colors.HexColor('#162b45')
MUTED = colors.HexColor('#46617b')
ACCENT = colors.HexColor('#245388')
RULE = colors.HexColor('#d9e3ed')
PANEL = colors.HexColor('#f2f6fa')
WIDTH = A4[0] - 96

def resolve_local(source: Path, url: str) -> Path:
    relative = urlsplit(url)
    if relative.scheme or relative.netloc or not relative.path:
        raise ValueError(f'Expected a repository link in {source.name}: {url}')
    target = (source.parent / relative.path).resolve()
    if not target.is_relative_to(KIT) or not target.is_file():
        raise ValueError(f'Missing repository target in {source.name}: {url}')
    return target

def public_link(source: Path, url: str) -> str:
    parsed = urlsplit(url)
    if parsed.scheme == 'https' and parsed.netloc:
        return url
    if url.startswith('#'):
        return url
    target = resolve_local(source, url)
    suffix = ('#' + parsed.fragment) if parsed.fragment else ''
    return PUBLIC + quote(target.relative_to(ROOT).as_posix()) + suffix

def read_document(source: Path):
    markup = MARKDOWN.render(source.read_text(encoding='utf-8-sig'))
    root = html.fragment_fromstring(markup, create_parent='div')
    headings = root.findall('./h1')
    if len(headings) != 1 or len(' '.join(root.itertext()).strip()) < 300:
        raise ValueError(f'{source}: expected a title and a complete manual')
    for element in root.iterdescendants():
        if element.tag not in ALLOWED:
            raise ValueError(f'{source}: unsupported element {element.tag!r}')
        original = dict(element.attrib)
        element.attrib.clear()
        if element.tag == 'a':
            element.set('href', public_link(source, original['href']))
        elif element.tag == 'img':
            target = resolve_local(source, original['src'])
            element.set('src', str(target))
            element.set('alt', original.get('alt', ''))
        elif element.tag == 'ol' and original.get('start', '').isdigit():
            element.set('start', original['start'])
    return root

def write_web(root, destination: Path, folder: str, language: str) -> None:
    rendered = html.fromstring(html.tostring(root, encoding='unicode'))
    for element in rendered.iterdescendants('img'):
        original = Path(element.get('src'))
        output = destination / 'imagenes' / original.name
        output.parent.mkdir(parents=True, exist_ok=True)
        copyfile(original, output)
        element.set('src', f'/manuales/{folder}/imagenes/{quote(original.name)}')
        element.set('loading', 'lazy')
    rendered.set('lang', language)
    output = destination / f'Manual-{language}.html'
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(html.tostring(rendered, encoding='unicode', method='html') + '\n', encoding='utf-8')

def register_fonts(fonts: Path) -> None:
    for name, file in (
        ('Body', 'segoeui.ttf'), ('BodyBold', 'segoeuib.ttf'),
        ('BodyItalic', 'segoeuii.ttf'), ('BodyBoldItalic', 'segoeuiz.ttf'),
        ('Mono', 'consola.ttf'),
    ):
        pdfmetrics.registerFont(TTFont(name, str(fonts / file)))
    pdfmetrics.registerFontFamily('Body', normal='Body', bold='BodyBold',
                                 italic='BodyItalic', boldItalic='BodyBoldItalic')

def styles() -> dict[str, ParagraphStyle]:
    base = ParagraphStyle('Text', fontName='Body', fontSize=10.4,
                          leading=15, textColor=INK, spaceAfter=8)
    return {
        'p': base,
        'h1': ParagraphStyle('Title', parent=base, fontName='BodyBold', fontSize=26,
                             leading=31, spaceAfter=16, keepWithNext=True),
        'h2': ParagraphStyle('Heading2', parent=base, fontName='BodyBold', fontSize=16,
                             leading=21, spaceBefore=13, spaceAfter=7, keepWithNext=True),
        'h3': ParagraphStyle('Heading3', parent=base, fontName='BodyBold', fontSize=12,
                             leading=17, spaceBefore=9, keepWithNext=True),
        'h4': ParagraphStyle('Heading4', parent=base, fontName='BodyBold', keepWithNext=True),
        'cell': ParagraphStyle('Table cell', parent=base, fontSize=9.4, leading=13, spaceAfter=0),
        'pre': ParagraphStyle('Code', parent=base, fontName='Mono', fontSize=8.2, leading=11,
                              leftIndent=10, rightIndent=10, spaceBefore=5, spaceAfter=9, backColor=PANEL),
    }

def inline(node) -> str:
    chunks = [escape(node.text or '', quote=False)]
    for child in node:
        tag = child.tag
        value = inline(child)
        if tag in {'strong','em','sub','sup'}:
            name = {'strong':'b', 'em':'i'}.get(tag, tag)
            chunks.append(f'<{name}>{value}</{name}>')
        elif tag in {'s', 'del'}:
            chunks.append(f'<strike>{value}</strike>')
        elif tag == 'code':
            chunks.append(f'<font name="Mono" size="9">{value}</font>')
        elif tag == 'a':
            href = escape(child.get('href'), quote=True)
            chunks.append(f'<link href="{href}" color="#245388"><u>{value}</u></link>')
        elif tag == 'br':
            chunks.append('<br/>')
        else:
            raise ValueError(f'Unsupported inline element: {tag}')
        chunks.append(escape(child.tail or '', quote=False))
    return ''.join(chunks)

def picture(node) -> Image:
    filename = node.get('src')
    with Raster.open(filename) as image:
        raster = image.convert('RGB') if image.format == 'WEBP' else image.copy()
        width,height = raster.size
    if filename.lower().endswith('.webp'):
        from io import BytesIO
        stream = BytesIO()
        raster.save(stream, format='PNG')
        stream.seek(0)
        filename = stream
    scale = min(WIDTH / width, 280 / height, 1)
    return Image(filename, width * scale, height * scale, hAlign='LEFT')

def block(node, design) -> list:
    tag = node.tag
    if tag == 'p' and len(node) == 1 and node[0].tag == 'img' and not (node.text or '').strip():
        return block(node[0], design)
    if tag in {'p','h1','h2','h3','h4'}:
        return [Paragraph(inline(node), design[tag])]
    if tag == 'img':
        return [picture(node), Spacer(1, 10)]
    if tag == 'pre':
        value = node.text_content().rstrip('\n')
        return [Preformatted(value, design['pre'], maxLineLength=96)]
    if tag in {'ol','ul'}:
        items = []
        for child in node:
            if len(child) and all(ch.tag in {'p','ol','ul','pre'} for ch in child):
                content = [item for element in child for item in block(element, design)]
            else:
                content = [Paragraph(inline(child), design['p'])]
            items.append(ListItem(content))
        group = ListFlowable(items, bulletType='1' if tag == 'ol' else 'bullet',
                             start=int(node.get('start', '1')) if tag == 'ol' else None,
                             leftIndent=18, bulletFontName='Body', bulletFontSize=10)
        return [group, Spacer(1, 6)]
    if tag == 'blockquote':
        return [part for child in node for part in block(child, design)]
    if tag == 'table':
        rows = [[Paragraph(inline(cell), design['cell']) for cell in row] for row in node.xpath('.//tr')]
        table = LongTable(rows, colWidths=[WIDTH / len(rows[0])] * len(rows[0]),
                          repeatRows=1, hAlign='LEFT')
        table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), PANEL), ('LINEBELOW',(0,0),(-1,0),0.7,RULE),
            ('LINEBELOW',(0,1),(-1,-1),0.35,RULE), ('VALIGN',(0,0),(-1,-1),'TOP'),
            ('LEFTPADDING',(0,0),(-1,-1),9), ('RIGHTPADDING',(0,0),(-1,-1),9),
            ('TOPPADDING',(0,0),(-1,-1),7), ('BOTTOMPADDING',(0,0),(-1,-1),7),
        ]))
        return [table, Spacer(1, 10)]
    if tag == 'hr':
        return [Spacer(1, 8)]
    raise ValueError(f'Unsupported block element: {tag}')

def write_pdf(root, output: Path, language: str) -> None:
    title = root.find('./h1').text_content()
    doc = SimpleDocTemplate(str(output), pagesize=A4, leftMargin=48, rightMargin=48,
                            topMargin=53, bottomMargin=49, title=title, author='CoolCode',
                            pageCompression=1, invariant=1, lang=language)
    style = styles()
    sections = [[]]
    for element in root:
        if element.tag == 'h2' and sections[-1]:
            sections.append([])
        sections[-1].append(element)
    story = []
    for section in sections:
        flowables = [item for element in section for item in block(element, style)]
        has_picture = any(element.tag == 'img' or element.find('.//img') is not None
                          for element in section)
        story.extend([KeepTogether(flowables)] if has_picture else flowables)

    def page_footer(canvas, page):
        canvas.setStrokeColor(RULE)
        canvas.line(48, 36, A4[0] - 48, 36)
        canvas.setFont('Body', 8)
        canvas.setFillColor(MUTED)
        canvas.drawString(48, 23, 'CoolCode')
        canvas.drawRightString(A4[0]-48, 23, str(page.page))

    doc.build(story, onFirstPage=page_footer, onLaterPages=page_footer)

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fonts', type=Path, default=Path('C:/Windows/Fonts'))
    parser.add_argument('--web-root', type=Path, action='append', default=[])
    args = parser.parse_args()
    register_fonts(args.fonts)
    documents = [(folder, 'Manual-es', 'es') for folder in PRODUCTS]
    documents.append(('MDXViewer', 'Quick-start-en', 'en'))
    for folder, name, language in documents:
        source = KIT / folder / 'docs' / f'{name}.md'
        root = read_document(source)
        pdf = source.with_suffix('.pdf')
        write_pdf(root, pdf, language)
        if folder == 'ProjectZipper':
            copyfile(pdf, pdf.with_name('ProjectZipper_Mini_manual_ES.pdf'))
        if language == 'es':
            for webroot in args.web_root:
                destination = webroot / 'manuales' / folder
                write_web(root, destination, folder, language)
                copyfile(pdf, destination / pdf.name)
        print(f'{folder}/{name}: {pdf.stat().st_size} bytes')
if __name__ == '__main__':
    main()
