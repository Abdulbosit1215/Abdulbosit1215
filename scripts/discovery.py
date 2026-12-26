"""Mirror the first dated note from the public portfolio. Keep the last good note offline."""
from html.parser import HTMLParser
from pathlib import Path
from datetime import date
import re
import sys
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
NOTE = ROOT / 'activity' / 'discovery.md'
START, END = '<!-- discovery:start -->', '<!-- discovery:end -->'

class Journal(HTMLParser):
    def __init__(self):
        super().__init__()
        self.started = self.closed = False
        self.parts, self.current, self.day = {}, None, None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'section' and attrs.get('id') == 'journal':
            self.started = True
        if not self.started or self.closed:
            return
        if tag == 'time':
            self.day = date.fromisoformat(attrs['datetime'])
        if tag in ('h3', 'p'):
            self.current = tag
            self.parts[tag] = ''

    def handle_data(self, text):
        if self.current:
            self.parts[self.current] += text

    def handle_endtag(self, tag):
        if tag == self.current:
            self.current = None
        if self.started and tag in ('article','section'):
            self.closed = True
            self.current = None

def clean(value):
    value = ' '.join(value.split())
    return re.sub(r'([\\<>&#@*_~{}\[\]`|!])', r'\\\1', value)

def extract(page):
    parser = Journal()
    parser.feed(page)
    title, body = (clean(parser.parts[k]) for k in ('h3','p'))
    if not parser.day or not title or not body or len(body) > 500:
        raise ValueError('Incomplete journal entry')
    return (f'**{parser.day:%d %b %Y} · [{title}](https://abdulbosit1215.github.io/#journal)** '
            + body).strip()

def insert(md):
    before, sep, rest = md.partition(START)
    if not sep or END not in rest:
        raise ValueError('Missing journal markers')
    return before + START + '\n' + NOTE.read_text('utf-8').strip() + '\n' + END + rest.split(END,1)[1]

if __name__ == '__main__':
    if len(sys.argv)>1:
        html = Path(sys.argv[1]).read_text('utf-8')
    else:
        url='https://raw.githubusercontent.com/Abdulbosit1215/abdulbosit1215.github.io/main/index.html'
        with urllib.request.urlopen(url,timeout=15) as response:
            html=response.read(1_000_000).decode('utf-8')
    NOTE.write_text(extract(html)+'\n',encoding='utf-8',newline='\n')
    path=ROOT/'README.md'
    if START in path.read_text('utf-8'):
        path.write_text(insert(path.read_text('utf-8')),encoding='utf-8',newline='\n')
