from docx import Document
from docx.enum.text import WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.shared import Pt, Cm


def set_default_style(document: Document) -> None:
    style = document.styles['Normal']
    style.font.name = 'Times New Roman'
    style.font.size = Pt(12)


def add_heading_line(document: Document) -> None:
    p = document.add_paragraph('Spolek rodičů při Gymnáziu Brno, Vídeňská')
    p.runs[0].underline = True

    p2 = document.add_paragraph()
    p2.paragraph_format.tab_stops.add_tab_stop(Cm(12))
    p2.paragraph_format.tab_stops.add_tab_stop(Cm(18), WD_TAB_ALIGNMENT.LEFT, WD_TAB_LEADER.DOTS)
    p2.add_run('\tDOKLAD č.\t')


def add_dotted_line(document: Document, left_text: str = '', tab_cm: float = 18.0) -> None:
    p = document.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.tab_stops.add_tab_stop(Cm(tab_cm), WD_TAB_ALIGNMENT.LEFT, WD_TAB_LEADER.DOTS)
    p.add_run(f'{left_text}\t')


def add_two_column_line(document: Document, left_text: str, right_text: str) -> None:
    p = document.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.tab_stops.add_tab_stop(Cm(10), WD_TAB_ALIGNMENT.LEFT, WD_TAB_LEADER.DOTS)
    p.paragraph_format.tab_stops.add_tab_stop(Cm(12))
    p.paragraph_format.tab_stops.add_tab_stop(Cm(18), WD_TAB_ALIGNMENT.LEFT, WD_TAB_LEADER.DOTS)
    p.add_run(f'{left_text}\t\t{right_text}\t')


def add_separator(document: Document) -> None:
    document.add_paragraph('―' * 58)


def build_document(path: str) -> None:
    doc = Document()
    set_default_style(doc)

    add_heading_line(doc)

    h1 = doc.add_paragraph('I. ŽÁDOST')
    h1.runs[0].bold = True
    h1.runs[0].underline = True

    doc.add_paragraph('Žádám Spolek rodičů o poskytnutí finančního příspěvku z rozpočtu SR, a to na:')
    add_dotted_line(doc)
    add_two_column_line(doc, 'Ve výši Kč.', 'Pro PK')
    add_two_column_line(doc, 'Příspěvek je určen pro studenty třídy', '')
    add_two_column_line(doc, 'Datum', 'Žadatel')
    add_dotted_line(doc, 'Stanovisko SR')
    add_dotted_line(doc, 'Datum', tab_cm=8.0)

    add_separator(doc)

    h2 = doc.add_paragraph('II. ZÁLOHA')
    h2.runs[0].bold = True
    h2.runs[0].underline = True

    add_two_column_line(doc, 'Příspěvek SR resp. záloha ve výši', 'Kč byla předána')
    add_two_column_line(doc, 'dne', 'Zástupci profesorů')
    add_two_column_line(doc, 'Předal', 'Převzal')

    add_separator(doc)

    h3 = doc.add_paragraph('III. PŘEVOD HOTOVOSTI')
    h3.runs[0].bold = True
    h3.runs[0].underline = True

    add_two_column_line(doc, 'Záloha ve výši', 'Kč byla předána dne')
    add_two_column_line(doc, 'zástupcem profesorů', 'žadatel')
    add_two_column_line(doc, 'Předal', 'Převzal')

    add_separator(doc)

    h4 = doc.add_paragraph('IV. VYÚČTOVÁNÍ')
    h4.runs[0].bold = True
    h4.runs[0].underline = True

    add_two_column_line(doc, 'Záloha v původní výši', 'Kč byla vyúčtována dne')
    add_two_column_line(doc, 'skutečně čerpáno', 'Kč, z toho vyplývá přeplatek')
    add_dotted_line(doc, 'nedoplatek', tab_cm=8.0)
    add_two_column_line(doc, 'Přeplatek ve výši', 'Kč vrácen')
    add_two_column_line(doc, 'Předal', '')
    add_two_column_line(doc, 'Přijal', '')
    add_two_column_line(doc, 'Převzato SR', '')
    add_two_column_line(doc, 'Datum', '')
    doc.add_paragraph()
    add_two_column_line(doc, 'Nedoplatek ve výši', 'Kč vyplacen dne')
    add_two_column_line(doc, '', 'SR')
    add_two_column_line(doc, 'Převzal', '')
    add_two_column_line(doc, 'Přijal', '')
    add_two_column_line(doc, 'Datum', '')

    doc.save(path)


if __name__ == '__main__':
    build_document('zadost_prispevek_sablona.docx')
