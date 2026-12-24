import re
from html.parser import HTMLParser
VOID=set('area base br col embed hr img input link meta source track wbr'.split())
class N:
    __slots__=('name','attrs','s','cs','ce','e','kids','par')
    def __init__(s,name,attrs,st,par): s.name=name;s.attrs=dict(attrs);s.s=st;s.cs=s.ce=s.e=None;s.kids=[];s.par=par
    @property
    def cls(s): return (s.attrs.get('class') or '').split()
class P(HTMLParser):
    def __init__(s,t):
        super().__init__(convert_charrefs=False);s.t=t;s.ls=[0]
        for m in re.finditer('\n',t): s.ls.append(m.end())
        s.root=N('#root',[],0,None);s.root.cs=0;s.st=[s.root];s.feed(t);s.close()
        for n in s.st[::-1]: n.ce=n.e=len(t)
    def off(s): l,c=s.getpos();return s.ls[l-1]+c
    def handle_starttag(s,tag,a):
        o=s.off();e=o+len(s.get_starttag_text());top=s.st[-1]
        if (tag=='li' and top.name=='li') or (top.name=='p' and tag in('p','div','ul','ol','h2','h3','table','section')) or (tag in('td','th') and top.name in('td','th')) or(tag=='tr' and top.name=='tr'): s.pop(o)
        n=N(tag,a,o,s.st[-1]);n.cs=e;s.st[-1].kids.append(n)
        if tag in VOID: n.ce=n.e=e
        else: s.st.append(n)
    def handle_startendtag(s,tag,a):
        o=s.off();e=o+len(s.get_starttag_text());n=N(tag,a,o,s.st[-1]);n.cs=n.ce=n.e=e;s.st[-1].kids.append(n)
    def pop(s,o,e=None): n=s.st.pop();n.ce=o;n.e=e if e else o
    def handle_endtag(s,tag):
        o=s.off();e=s.t.index('>',o)+1
        for i in range(len(s.st)-1,0,-1):
            if s.st[i].name==tag:
                while len(s.st)-1>i: s.pop(o)
                s.pop(o,e);return
def walk(n):
    for k in n.kids:
        yield k
        yield from walk(k)
def txt(h):
    import html
    h=re.sub(r'<(script|style|svg)\b.*?</\1>|<!--.*?-->',' ',h,flags=re.S)
    return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',h))).strip()
