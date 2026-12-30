"""Merges the act list, tracks, sound scores and links into data.js, and refuses bad data.
Acts keep their order for ever: share links depend on it. Add new acts at the end."""
import json,re,sys,os
H=os.path.dirname(os.path.abspath(__file__));J=lambda f:json.load(open(os.path.join(H,f)))
acts=J('acts.json');fav=J('favourites.json');links=J('links.json');songs=J('songs.json');trails=J('trails.json');genres=J('genres.json')
ids={a['id'] for a in acts}|{f['id'] for f in fav};bad=[]
for a in acts:
    if a.get('v') and (len(a['v'])!=6 or not all(0<=x<=9 for x in a['v'])):bad.append(a['id']+': v')
    if 'k' in a:bad.append(a['id']+': personal rating, keep these out of the repo')
    if not a['d'] or set(a['d'])-set('wtfsu'):bad.append(a['id']+': day')
    for t in a.get('t',[])+a.get('l',[]):
        if not re.fullmatch(r'[\w-]{11}',t[1]):bad.append(a['id']+': '+t[0])
    if re.search(r"\byou(r|'re)?\b|lane",a['n']) :bad.append(a['id']+': note speaks to one person: '+a['n'])
seen=set()
for x in links:
    if len(x)!=4 or x[0] not in ids or x[1] not in ids or x[3] not in('fact','claim','ear'):bad.append(str(x));continue
    k=tuple(sorted(x[:2]));bad+=[f'twice {k}'] if k in seen else [];seen.add(k)
bad+=[str(s) for s in songs if s[0] not in ids or s[2] not in('en','es','ca') or s[3] not in(1,2,3)]
placed={a['id'] for a in acts if a.get('v')};bad+=[t['id']+': '+s[0] for t in trails for s in t['s'] if s[0] not in placed]
got={s[0] for t in trails for s in t['s']};bad+=['on no trail: '+i for i in placed-got]
gid={t['id'] for t in trails};bad+=[f'grade {i}: {g}' for i,x in genres.items() for g,n in x.items() if i not in ids or g not in gid or n not in(1,2,3)]
bad+=['no grades: '+i for i in placed|{f['id'] for f in fav} if i not in genres]
bad+=[f"trail {t['id']} has ungraded {s[0]}" for t in trails for s in t['s'] if t['id'] not in genres.get(s[0],{})]
if len(ids)!=len(acts)+len(fav):bad.append('duplicate id')
if bad:sys.exit('\n'.join(bad))
row=lambda l:'[\n'+',\n'.join(json.dumps(x,ensure_ascii=False,separators=(',',':')) for x in l)+'\n]'
open(os.path.join(H,'..','data.js'),'w').write(f'window.ACTS={row(acts)};\nwindow.FAVS={row(fav)};\nwindow.LINKS={row(links)};\nwindow.SONGS={row(songs)};\nwindow.TRAILS={row(trails)};\nwindow.GENRES={json.dumps(genres,separators=(",",":"))};\n')
print(len(acts),'acts',sum('v' in a for a in acts),'placed',len(fav),'favourites',len(links),'links',sum(x[3]=='fact' for x in links),'checked',sum(x[3]=='claim' for x in links),'unchecked',len(songs),'songs',len(trails),'trails')
