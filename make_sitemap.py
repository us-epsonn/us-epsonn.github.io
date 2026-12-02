from pathlib import Path
import sys
from xml.etree.ElementTree import Element,SubElement,ElementTree
base=sys.argv[1].rstrip('/')+'/'
root=Element('urlset',xmlns='http://www.sitemaps.org/schemas/sitemap/0.9')
for p in ['']+[x.as_posix() for x in sorted(Path('articles').glob('*.html'))]:
 SubElement(SubElement(root,'url'),'loc').text=base+p
ElementTree(root).write('sitemap.xml',encoding='utf-8',xml_declaration=True)
Path('robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'sitemap.xml\n')
