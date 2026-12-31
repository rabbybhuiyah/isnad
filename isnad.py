#!/usr/bin/env python3
"""Isnad: an advisory board that only speaks from sources. Standard library only.
  python isnad.py find "plain words"      search evidence, decisions and research
  python isnad.py ask "your decision"     write a file to paste into any AI
  python isnad.py new "your decision"     start and log a decision
  python isnad.py due                     decisions ready for review
  python isnad.py done ID "what happened" record a result
  python isnad.py check                   confirm the folder is complete"""
import csv,datetime as dt,json,re,subprocess,sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
R=Path(__file__).resolve().parent;P=R/'private';LOG=P/'decisions'/'log.csv'
F=['id','date','question','choice','review_date','result']
def board(*a):
    r=subprocess.run([sys.executable,str(R/'board/scripts/retrieve.py'),*a],capture_output=True,text=True,encoding='utf-8')
    return (r.stdout or r.stderr).strip()
def rows():
    if not LOG.exists(): return []
    with open(LOG,encoding='utf-8',newline='') as f: return list(csv.DictReader(f))
def save(x):
    LOG.parent.mkdir(parents=True,exist_ok=True)
    with open(LOG,'w',encoding='utf-8',newline='') as f: w=csv.DictWriter(f,F);w.writeheader();w.writerows(x)
def slug(t): return re.sub(r'[^\w ]','',t).strip()[:60].strip() or 'decision'
def free(p):
    n=2;q=p
    while q.exists(): q=p.with_name(f'{p.stem} {n}{p.suffix}');n+=1
    return q
def notes(q):
    w={x for x in re.findall(r'\w+',q.lower()) if len(x)>3};out=[]
    for d in('decisions','research'):
        for f in sorted((P/d).glob('*.md')):
            for para in f.read_text(encoding='utf-8').split('\n\n'):
                n=sum(x in para.lower() for x in w)
                if n and n>=min(2,len(w)): out.append((n,f.name,' '.join(para.split())[:260]))
    return sorted(out,reverse=True)[:5]
def past(q): return '\n'.join(f'- {f}: {t}' for _,f,t in notes(q)) or '- Nothing earlier matches.'
def main(a):
    if not a or a[0] not in('find','ask','new','due','done','check'): print(__doc__);return 1
    c,t,today=a[0],' '.join(a[1:]).strip(),dt.date.today()
    if c in('find','ask','new') and not t: print('Add your words in quotes after the command.');return 1
    if c=='find': print(board('search',t,'-n','5'));print('\n== Your decisions and research\n'+past(t))
    if c=='ask':
        rd=lambda n:(R/'board/references'/n).read_text(encoding='utf-8')
        body=f"""# Board session: {t}

You are running an evidence-based advisory board. Follow the rules below exactly.

- Advisors may speak only from the evidence listed here. Cite its id. No id, no opinion.
- Respect each record's limits. Name guests as guests.
- If an advisor has nothing relevant, say that they abstain.
- Anything else is the Chair's own analysis, and is labelled that way.
- Write "Naval's material suggests", never "Naval says you should".
- If the person seems in distress, stop the session and respond to them with care.

## Coverage
{board('coverage')}

## Evidence found
{board('search',t,'-n','10')}

## Earlier decisions and research
{past(t)}

## Process
{rd('DECISION_ENGINE.md')}

{rd('BOARD_CHAIR.md')}

{rd('REPORT_TEMPLATE.md')}
"""
        (P/'packets').mkdir(parents=True,exist_ok=True);f=free(P/'packets'/f'{today} {slug(t)}.md');f.write_text(body,encoding='utf-8')
        print('Written:',f.relative_to(R),'\nPaste the whole file into your AI chat. It may include private notes.')
        if 'NO STRONG MATCH' in body: print('No strong evidence matched. Try plainer words.')
    if c=='new':
        x=rows();i=max([int(r['id']) for r in x],default=0)+1;rv=today+dt.timedelta(days=90)
        (P/'decisions').mkdir(parents=True,exist_ok=True);f=free(P/'decisions'/f'{today} {slug(t)}.md')
        f.write_text(f"# {t}\n\nDate: {today}. Review: {rv}. Id: {i}.\n\n## Decision\n\n## Why\n\n## Evidence used (ids)\n\n## Strongest objection\n\n## First step this week\n\n## What would change this decision\n\n## Result at review\n",encoding='utf-8')
        save(x+[dict(id=i,date=today,question=t,choice='',review_date=rv,result='')]);print('Started decision',i,'in',f.relative_to(R),'\nReview on',rv)
    if c=='due':
        o=[r for r in rows() if not r['result']];d=[r for r in o if r['review_date']<=str(today)]
        for r in d: print(f"Ready: {r['id']} {r['question']} (due {r['review_date']})")
        if not d: print('Nothing is ready for review.')
        for r in o:
            if r not in d: print(f"Later: {r['id']} {r['question']} ({r['review_date']})")
    if c=='done':
        x=rows();m=[r for r in x if len(a)>2 and r['id']==a[1]]
        if not m: print('Use: python isnad.py done ID "what happened"');return 1
        m[0]['result']=' '.join(a[2:]);save(x);print('Recorded for decision',a[1])
    if c=='check':
        n=0;ids=set();bad=0
        for f in (R/'board/references/advisors').glob('*/evidence.jsonl'):
            for l in f.read_text(encoding='utf-8').splitlines():
                if l.strip():
                    e=json.loads(l);n+=1;bad+=e['id'] in ids or not all(e.get(k) for k in('claim','limits','loc','speaker'));ids.add(e['id'])
        miss=[p for p in('CLAUDE.md','board/SKILL.md','board/references/DECISION_ENGINE.md') if not (R/p).exists()]
        print(n,'records,',bad,'faulty. Missing files:',', '.join(miss) or 'none');return 1 if bad or miss else 0
    return 0
sys.exit(main(sys.argv[1:]))
