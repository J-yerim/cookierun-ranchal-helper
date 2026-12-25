import json,re,glob
raw=json.load(open(glob.glob('/tmp/claude-tool-results/*/mcp-remote-devices-Claude_Browser__javascript_tool-ntkqcrclzeeh-ada63bd4.txt')[0]))
t=raw[0]['text'];t=json.loads(t[:t.rindex('"')+1]) if t.startswith('"') else t
W,_=json.JSONDecoder().raw_decode(t[t.index('{'):])
D=json.load(open('live/data.json'))
nz=lambda s:re.sub(r'\s|/','',s)
def ck(s):
    s=re.sub(r' [a-z].*','',s).strip();s=re.sub(r'(맛|)\s*쿠키$','',s);return nz(s)
cm={ck(c[1]):c for c in W['C']};pm={nz(p[1]):p for p in W['P'] if p[1]};tm={nz(x[1]):x for x in W['R']}
def k1(l):
    l=l.replace('Slightly','').replace('slightly','')
    cd=re.search(r'cool ?-?down|cool ?time|interval|delay|penalty|required|requirement|number of times to|charge time|time (needed|taken)|drain(?!\s*reduction)',l,re.I)
    if re.search(r'increase reduced|rate of increase$',l):return -1
    up=re.search(r'increas|\bmore\b|strengthen|extended|improv|enhanc|higher|longer|faster|larger|bigger|\bexpand',l,re.I)
    dn=re.search(r'reduc|decreas|lower|shorten|fewer|\bless\b|removed',l,re.I)
    if up and dn:return 0 if re.search('no longer',l) else 2
    if up:return -1 if cd else 1
    if dn:return 1 if cd else -1
    return 0
for _k in 'CRP':
    for _c in W[_k]:
        for e in _c[4]:
            if not e[2]:continue
            v={k1(l) for l in e[2].split(' / ')}
            e.append(e[1]);e[1]='x' if 2 in v or (1 in v and -1 in v) else 'u' if 1 in v else 'n' if -1 in v else ''
