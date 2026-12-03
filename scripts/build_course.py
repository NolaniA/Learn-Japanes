"""Compile editable course.txt into offline JavaScript data."""
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
levels=[]
for line in (ROOT/'course.txt').read_text(encoding='utf-8').splitlines():
    if not line.strip(): continue
    if line.startswith('# '):
        code,title,goal=line[2:].split('|'); levels.append(dict(id=code,title=title,goal=goal,lessons=[])); continue
    title,body,e1,e2,vocab,question,answer,distractors,why,practice=line.split('|')
    lv=levels[-1]; lid=f"{lv['id'].lower()}-{len(lv['lessons'])+1:02d}"
    words=[dict(zip(('word','reading','meaning'),v.split('~'))) for v in vocab.split(';')]
    qs=[dict(question=question,answer=answer,options=[answer,*distractors.split(';')],explanation=why)]
    for word in words:
        qs.append(dict(question=f"{word['word']} ({word['reading']}) หมายถึงอะไร?",answer=word['meaning'],options=[w['meaning'] for w in words],explanation=f"{word['word']} อ่าน {word['reading']} หมายถึง {word['meaning']}"))
    lv['lessons'].append(dict(id=lid,title=title,body=body,examples=[e1,e2],vocab=words,quiz=qs,practice=practice))
(ROOT/'data'/'course.js').write_text('window.COURSE = '+json.dumps(levels,ensure_ascii=False,indent=2)+';\n',encoding='utf-8')
print(f"Compiled {sum(len(l['lessons']) for l in levels)} lessons")
