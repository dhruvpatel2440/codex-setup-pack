#!/usr/bin/env python3
"""Validate scene timeline; usage: python validate_timeline.py timeline.json."""
import json, math, sys

def validate(d):
    for k in ('duration','fps','width','height'):
        v=d.get(k)
        if type(v) not in (int,float) or not math.isfinite(v) or v<=0: raise ValueError(f'Invalid {k}')
    fps=d['fps']
    if any(type(d[k]) is not int for k in ('fps','width','height')): raise ValueError('fps and dimensions must be integers')
    scenes=d.get('scenes')
    if not isinstance(scenes,list) or not scenes: raise ValueError('No scenes')
    last=0
    for i,s in enumerate(scenes):
        for k in ('start','end'):
            if type(s.get(k)) not in (int,float) or not math.isfinite(s[k]): raise ValueError(f'Scene {i}: invalid {k}')
        for k in ('text','emotion','action','palette','transition'):
            if not isinstance(s.get(k),str) or (k!='text' and not s[k].strip()): raise ValueError(f'Scene {i}: invalid {k}')
        a,b=round(s['start']*fps),round(s['end']*fps)
        if a!=last or b<=a or s['start']<0 or s['end']>d['duration']+1e-8: raise ValueError(f'Scene {i}: gap, overlap or invalid interval')
        last=b
    if last!=round(d['duration']*fps): raise ValueError('Final scene does not reach duration')
    return last
if __name__=='__main__':
    try:
        with open(sys.argv[1],encoding='utf8') as f: data=json.load(f)
        print(f'PASS: {validate(data)} frames')
    except (ValueError,KeyError,IndexError,TypeError,OSError) as e:
        sys.exit(f'FAIL: {e}')
