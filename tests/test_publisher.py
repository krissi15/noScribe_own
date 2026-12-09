"""Herausgeberangabe (Prüfung C6).

Bis 0.7.6 nannten Installer, Kopfzeile, Startbild und Über-Dialog das
Ministerium der Justiz als Herausgeber, obwohl die Anwendung aus einem privaten
Projekt stammt. Eine Behörde darf dort erst stehen, wenn sie die Anwendung
tatsächlich herausgibt -- dann gehört dieser Test angepasst, nicht umgangen.
"""

import pytest

AUTHORITY = 'Ministerium der Justiz'

SOURCES = [
    'pyinstaller/nsis_template.txt',   # Publisher, CompanyName
    'noScribe/dialogs/about.py',       # Über-Dialog
    'scripts/make_assets.py',          # Startbild
]


@pytest.mark.parametrize('relative', SOURCES)
def test_no_authority_is_named_as_publisher(root, relative):
    text = (root / relative).read_text(encoding='utf-8')
    assert AUTHORITY not in text, relative


def test_header_line_names_no_authority(root):
    files = sorted((root / 'trans').glob('noScribe.*.yml'))
    assert files
    for path in files:
        assert AUTHORITY not in path.read_text(encoding='utf-8'), path.name
