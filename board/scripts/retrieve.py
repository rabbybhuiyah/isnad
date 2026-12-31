#!/usr/bin/env python3
"""Selective retrieval for the advisory board. Standard library only.
  retrieve.py coverage                          who has evidence, and on which topics
  retrieve.py search "founder burnout" [--tags burnout,risk] [--advisor SLUG] [-n 8]
  retrieve.py browse --tags risk,decision-making [--advisor SLUG] [--own]
                                                one line per record; best way to find ideas, since wording differs
  retrieve.py get HU-E012 HG-E030               full records with source links
Search returns matching evidence and framework headings, not whole files."""
import argparse,json,os,re,sys,math
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
R=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'references')
STOP=set('the a an and or of to in for on is it my we our i should with be do this that at as by from how what when whether not are was if can vs versus than into about their they them you your have has had'.split())
SYN={'hire':'hiring','outsource':'hiring','price':'pricing','ads':'marketing','advertising':'marketing','brand':'branding','burnt':'burnout','exhausted':'burnout','tired':'burnout','invest':'investing','investment':'investing','money':'financial-literacy','near-miss':'almost','sunk':'loss','deadline':'urgent','gamble':'risk','quit':'persistence','pivot':'strategy','focus':'attention','stress':'emotion','experiment':'innovation','scale':'scaling','expansion':'scaling','referrals':'referral','clinic':'practice','shutdown':'quit','close':'quit','discount':'price','founder':'entrepreneurship'}
def stem(w):
    for s in('ations','ation','ings','ing','ers','ies','ed','es','s'):
        if w.endswith(s) and len(w)-len(s)>=4: return w[:-len(s)]
    return w
def toks(t): return [stem(w) for w in re.findall(r"[a-z0-9]+",t.lower()) if w not in STOP and len(w)>2]
def load():
    c=json.load(open(os.path.join(R,'coverage.json'),encoding='utf-8'));ev=[]
    for s,a in c['advisors'].items():
        p=os.path.join(R,'advisors',s,'evidence.jsonl')
        if a['active'] and os.path.exists(p):
            for l in open(p,encoding='utf-8'):
                if l.strip(): e=json.loads(l);e['advisor']=s;ev.append(e)
    return c,ev
def frameworks(c):
    out=[]
    for s,a in c['advisors'].items():
        p=os.path.join(R,'advisors',s,'mental-models.md')
        if a['active'] and os.path.exists(p):
            for b in re.split(r'^(?=### )',open(p,encoding='utf-8').read(),flags=re.M):
                if b.startswith('### '): out.append((s,b.split('\n',1)[0][4:],b))
    return out
def show(e,c,full=False):
    v=[c['videos'][x] for x in dict.fromkeys(q.split(':')[0] for q in e['loc'])]
    who=c['advisors'][e['advisor']]['name']+(' (own view)' if e['speaker']=='advisor' else ' corpus, NOT the advisor')
    print(f"[{e['id']}] {who} | speaker: {e['speaker']} | {e['class']}/{e['kind']} | confidence {e['confidence']}\n  claim: {e['claim']}\n  limits: {e['limits']}")
    if full:
        print('  context:',e['context'],'\n  at:',', '.join(e['loc']))
        for x in v: print('  source:',x['title'],x['url'])
def main():
    p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);s=p.add_subparsers(dest='cmd',required=True)
    s.add_parser('coverage');q=s.add_parser('search');q.add_argument('query');q.add_argument('--tags',default='');q.add_argument('--advisor');q.add_argument('-n',type=int,default=8)
    b=s.add_parser('browse');b.add_argument('--tags',required=True);b.add_argument('--advisor');b.add_argument('--own',action='store_true')
    g=s.add_parser('get');g.add_argument('ids',nargs='+');a=p.parse_args();c,ev=load()
    if a.cmd=='coverage':
        for k,v in c['advisors'].items():
            if not v['active']: print(f"{v['name']} ({k}): ABSTAINS, no source material");continue
            m=[e for e in ev if e['advisor']==k];own=Counter(t for e in m if e['speaker']=='advisor' for t in e['tags']);al=Counter(t for e in m for t in e['tags'])
            print(f"{v['name']} ({k}): {len(m)} records, {sum(e['speaker']=='advisor' for e in m)} by the advisor\n  "+', '.join(f"{t} {n} ({own[t]} own)" for t,n in al.most_common()))
            z=[t for t in c['tags'] if not al[t]];print('  no evidence on:',', '.join(z) or 'none')
        return 0
    if a.cmd!='get': ev=[e for e in ev if not e.get('blocked')] # recorded views that must never become advice
    if a.cmd=='get':
        ix={e['id']:e for e in ev};bad=0
        for i in a.ids:
            if i in ix and ix[i].get('blocked'): print(f'[{i}] BLOCKED: recorded for completeness, never use as guidance. Remove it.');bad=1
            elif i in ix: show(ix[i],c,True)
            else: print(f'[{i}] NOT FOUND. Do not cite it.');bad=1
        d=list(dict.fromkeys(x for i in a.ids if i in ix and not ix[i].get('blocked') for x in [c.get('disclose',{}).get(ix[i]['advisor']+'|'+ix[i]['speaker'])] if x))
        if d: print('\nDISCLOSE in the report (one line each):');[print(' -',x) for x in d]
        return bad
    if a.advisor and a.advisor not in c['advisors']: print('Unknown slug. Use one of:',', '.join(c['advisors']));return 1
    if a.advisor and not c['advisors'][a.advisor]['active']: print(f"{c['advisors'][a.advisor]['name']}: ABSTAINS, no source material. Nothing to search.");return 0
    if a.cmd=='browse':
        q={x.strip() for x in a.tags.split(',')};u=q-set(c['tags'])
        if u: print('Unknown tags:',', '.join(sorted(u)),'| valid:',', '.join(c['tags']))
        r=[e for e in ev if q&set(e['tags']) and (not a.advisor or e['advisor']==a.advisor) and (not a.own or e['speaker']=='advisor')]
        for e in sorted(r,key=lambda e:(e['advisor'],-len(q&set(e['tags'])),e['id'])): print(f"{e['id']} [{'own' if e['speaker']=='advisor' else e['speaker']}] {e['claim']}")
        print(len(r),'records. Run get on any you might use, and read its limits.');return 0
    raw=re.findall(r"[a-z0-9-]+",a.query.lower());T=set(toks(a.query))|{stem(SYN[w]) for w in raw if w in SYN};tg={t.strip() for t in a.tags.split(',') if t.strip()}|{SYN[w] for w in raw if w in SYN}|set(raw)&set(c['tags'])
    docs=[(e,set(toks(e['claim'])),set(toks(e['context']))) for e in ev if not a.advisor or e['advisor']==a.advisor]
    df=Counter(w for _,c1,c2 in docs for w in c1|c2);n=len(docs) or 1
    idf=lambda w:math.log(1+n/(1+df[w]))
    strong={};weak={}
    for e,c1,c2 in docs:
        hit=T&(c1|c2);tag=tg&set(e['tags'])
        if not hit and not tag: continue
        x=sum(idf(w)*(1.5 if w in c1 else .8) for w in hit)+.8*len(tag)+{'high':.3,'medium':.1}.get(e['confidence'],0)
        # strong = two query words, or one plus a matching tag, or two matching tags given explicitly
        ok=len(hit)>=2 or (hit and tag) or len(tag)>=2
        (strong if ok else weak).setdefault(e['advisor'],[]).append((x,e))
    if not strong: print('NO STRONG MATCH. Reword once with plain words for the behaviour behind the decision; if still none, advisors abstain on this point.')
    for k,l in strong.items():
        l.sort(key=lambda z:-z[0]);print(f"\n== {c['advisors'][k]['name']}: top {min(a.n,len(l))} of {len(l)} stronger matches")
        for x,e in l[:a.n]: print(f'({x:.1f})',end=' ');show(e,c)
    for k,l in weak.items():
        if k not in strong:
            l.sort(key=lambda z:-z[0]);print(f"\n== {c['advisors'][k]['name']}: only weak matches (one shared word or tag; usually not usable)")
            for x,e in l[:3]: print(f"  {e['id']} {e['claim'][:110]}")
    fs=[(sum(idf(w) for w in T if w in d) if len(T&d)>=2 else 0,s,h) for s,h,b in frameworks(c) if not a.advisor or s==a.advisor for d in [set(toks(b))]]
    fs=[f for f in sorted(fs,reverse=True) if f[0]>=5][:5]
    if fs:
        print('\n== Frameworks to consider (read the entry in references/advisors/<slug>/mental-models.md)')
        for x,s,h in fs: print(f'({x:.1f}) {s}: {h}')
    print('\nA match is a candidate, not proof of relevance. Read `limits` before using a record.');return 0
sys.exit(main())
