"""Draw small, legible previews for the two main utilities."""
from pathlib import Path
from base64 import b64encode
assets = Path(__file__).resolve().parents[1] / 'assets'

def picture(year):
    data=(assets/'src/sites'/f'CHG-0012-{year}.jpg').read_bytes()
    return f'<image width="600" height="235" preserveAspectRatio="xMidYMid slice" xlink:href="data:image/jpeg;base64,{b64encode(data).decode()}"/>'

def build():
    comparison = f"""<defs><clipPath id="left"><rect width="268" height="235"/></clipPath></defs>
    {picture(2025)}<g clip-path="url(#left)">{picture(2023)}</g>
    <path d="M268 0V235" stroke="#fff" stroke-width="5"/><circle cx="268" cy="115" r="35" fill="white"/>
    <path d="m260 104-10 11 10 11m16-22 10 11-10 11" stroke="#102442" fill="none" stroke-width="5"/>
    <circle cx="424" cy="86" r="29" fill="#ffc17a" stroke="#08182d" stroke-width="4"/>
    <text x="424" y="100" font-size="38" fill="#08182d" text-anchor="middle">1</text>"""
    spool = """<g fill="none" stroke-width="20" transform="rotate(-90 150 120)">
    <circle cx="150" cy="120" r="82" stroke="#83e0c7"/>
    <circle cx="150" cy="120" r="82" stroke="#ffc17a" stroke-dasharray="499 516"/>
    <circle cx="150" cy="120" r="82" stroke="#85bcff" stroke-dasharray="453 516"/></g>
    <text x="150" y="131" text-anchor="middle" fill="white" font-size="36">250 g</text>
    <text x="271" y="114" font-size="70" fill="#83e0c7">8 g</text>
    <text x="273" y="167" font-size="38" fill="#d7e7ff">to spare</text>"""
    for key,title,body in [('compare','Compare images',comparison),('spool','Check a print',spool)]:
        svg=f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="600" height="340" viewBox="0 0 600 340">
        <defs><clipPath id="frame"><rect width="600" height="340" rx="24"/></clipPath></defs>
        <g clip-path="url(#frame)" font-family="Arial, sans-serif" font-weight="bold">
        <rect width="600" height="340" fill="#10213c"/>{body}
        <rect y="235" width="600" height="105" fill="#182e4b"/>
        <text x="30" y="304" font-size="48" fill="white">{title}</text>
        <path d="M517 308l42-42m0 40v-40h-40" fill="none" stroke="#ffc17a" stroke-width="7"/></g></svg>"""
        (assets / f'tool-{key}.svg').write_text(svg,encoding='utf-8',newline='\n')

if __name__=='__main__':
    build()
