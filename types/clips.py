"""Extract clip frames: lines 'key src start dur [crop=w:h:x:y]' -> clips/key/0001.jpg... (1120 wide, 30 fps, no audio)."""
import sys, os, subprocess
J = '/tmp/claude-0/s/068610786061/scratchpad/types'
for line in open(f'{J}/clips.txt'):
    if not line.strip() or line.startswith('#'): continue
    p = line.split(); key, src, ss, dur = p[:4]; crop = p[4] if len(p) > 4 else None
    out = f'{J}/clips/{key}'; os.makedirs(out, exist_ok=True)
    for f in os.listdir(out): os.remove(f'{out}/{f}')
    vf = (f'crop={crop},' if crop else '') + 'fps=30,scale=1120:-2'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', ss, '-t', dur, '-i', f'{J}/vdl/{src}', '-an', '-vf', vf, '-q:v', '3', f'{out}/%04d.jpg'], check=True)
    print(key, len(os.listdir(out)))
