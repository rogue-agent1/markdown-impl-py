import re
def render(md):
    lines=md.split('\n'); html=[]; in_list=False; in_code=False
    for line in lines:
        if line.startswith('```'):
            if in_code: html.append('</code></pre>'); in_code=False
            else: html.append('<pre><code>'); in_code=True
            continue
        if in_code: html.append(line); continue
        if line.startswith('# '): html.append(f"<h1>{inline(line[2:])}</h1>"); continue
        if line.startswith('## '): html.append(f"<h2>{inline(line[3:])}</h2>"); continue
        if line.startswith('### '): html.append(f"<h3>{inline(line[4:])}</h3>"); continue
        if line.startswith('- ') or line.startswith('* '):
            if not in_list: html.append('<ul>'); in_list=True
            html.append(f"<li>{inline(line[2:])}</li>"); continue
        elif in_list: html.append('</ul>'); in_list=False
        if line.startswith('> '): html.append(f"<blockquote>{inline(line[2:])}</blockquote>"); continue
        if line.startswith('---'): html.append('<hr>'); continue
        if line.strip(): html.append(f"<p>{inline(line)}</p>")
    if in_list: html.append('</ul>')
    return '\n'.join(html)
def inline(text):
    text=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',text)
    text=re.sub(r'\*(.+?)\*',r'<em>\1</em>',text)
    text=re.sub(r'`(.+?)`',r'<code>\1</code>',text)
    text=re.sub(r'\[(.+?)\]\((.+?)\)',r'<a href="\2">\1</a>',text)
    text=re.sub(r'!\[(.+?)\]\((.+?)\)',r'<img src="\2" alt="\1">',text)
    return text
if __name__=="__main__":
    md="# Hello\n\nThis is **bold** and *italic*.\n\n- Item 1\n- Item 2\n\n> Quote\n\n`code`"
    html=render(md)
    assert '<h1>Hello</h1>' in html
    assert '<strong>bold</strong>' in html
    assert '<em>italic</em>' in html
    assert '<li>Item 1</li>' in html
    assert '<blockquote>Quote</blockquote>' in html
    print(html[:200])
    print("All tests passed!")
