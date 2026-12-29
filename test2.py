"""Style-2 test clip: Eight Jets cold open + XF-108 chapter (0–51 s)."""
import sys, subprocess
sys.path.insert(0, '/tmp/claude-0/s/068610786061/scratchpad/jets')
from engine import Cues
from engine2 import *

C = Cues(f'{J}/words.json')
def sp(ph): return C.find(ph)
def peek(ph):
    p = C.p; r = C.find(ph); C.p = p; return r
SC = []
def scene(ph, kind='content', **kw):
    t0 = peek(ph)[0] if isinstance(ph, str) else ph
    s = Scene(t0 - LEAD, kind, **kw); SC.append(s); return s
def img(s, key, cap, span_ph, note=None, circles=()):
    a, b = sp(span_ph); s.add(kind='img', key=key, cap=cap, span=(a, b), t=a, note=note, circles=list(circles)); return s
def side(s, cap, span_ph, icon=None, point=False):
    a, b = sp(span_ph); s.add(kind='side', cap=cap, span=(a, b), t=a, icon=icon, point=point); return s
def text(s, cap, span_ph):
    a, b = sp(span_ph); s.add(kind='text', cap=cap, span=(a, b), t=a); return s

CROP.update({'f20_flight': (.05, .08, .95, .92), 'yf12_side': (.03, .03, .97, .97), 'yf12_front': (.03, .03, .97, .97), 'tu95_side': (.04, .05, .96, .95), 'atlas_launch': (.03, .02, .97, .98)})

CROP['f20_flight'] = (.05, .08, .95, .92)
HUB = hub_canvas([('xf108_bw', 'XF-108'), ('mig_maks', 'MiG 1.44'), ('f20c_museum', 'F-20'), ('x32_ramp', 'X-32'),
                  ('lavi_museum', 'Lavi'), ('tsr2c_lynes', 'TSR-2'), ('yf23_hangar', 'YF-23'), ('arrowc_out', 'Arrow')])
def prev_end(t):
    e = 0
    for (_, a, b, _) in C.w:
        if b <= t - 0.05: e = b
    return e
def chapter(ph, idx, **kw):
    s0, e0 = peek(ph)
    h = Scene(max(prev_end(s0) + 0.15, s0 - 1.4), 'hub', idx=None); SC.append(h)
    z = Scene(s0 - 0.1, 'hub', idx=idx); SC.append(z)
    SC.append(Scene(s0 + 0.55, 'intro', **kw))
# ---------------- cold open ----------------
L0 = 'Eight Brilliant Jets'
s = scene('One was killed', label=L0); img(s, 'lavi_museum', 'Killed by a *single vote*', 'One was killed by a single vote')
img(s, 'tsr2c_lynes', '*Shot to pieces* by its own country', 'One was shot to pieces by its own country')
s = scene('And one was cut', label=L0); img(s, 'arrowc_out', 'Cut apart on *government orders*', 'And one was cut apart on government orders')
SC.append(Scene(peek('Eight brilliant jets')[0] - LEAD, 'hub', idx=None)); sp('Eight brilliant jets')
s = scene('none went to war', label=L0); text(s, '*None* went to war', 'none went to war')
s = scene('and the last one', label=L0); img(s, 'arrowc_side', "Still breaks a *nation's heart*", "the last one still breaks a nation's heart")

# ---------------- XF-108 ----------------
LX = 'XF-108 Rapier'; ICON = cutout('xf108_bw', (250, 125))
chapter('The XF-108 Rapier', 0, label=LX, cut='xf108_bw', tag='Mach 3 Interceptor')
sp('The Mach 3 Interceptor')
s = scene('that never left', label=LX, icon=ICON); img(s, 'xf108_bw', '*Never* left the ground', 'that never left the ground')
s = scene('In the 1950s', label=LX, icon=ICON); img(s, 'tu95c_intercept', 'America feared *Soviet bombers*', 'America feared Soviet bombers', note=('1950s', 20.7))
side(s, 'Coming over the *Arctic*', 'coming over the Arctic', icon='2744')
s = scene('The Rapier was designed', label=LX, icon=ICON); img(s, 'xf108_bw', '*3×* the speed of sound', 'three times the speed of sound')
side(s, 'Stop them *far from home*', 'and stop them far from home', point=True)
s = scene('But it was extremely', label=LX, icon=ICON); text(s, 'Extremely *expensive*', 'But it was extremely expensive')
s = scene('and the threat', label=LX, icon=ICON); img(s, 'tu95c_f4', 'From *bombers*', 'and the threat was shifting from bombers')
img(s, 'atlas_launch', 'To *ballistic missiles*', 'to ballistic missiles')
s = scene('In September 1959', label=LX, icon=ICON); text(s, '*Cancelled* in September 1959', 'In September 1959, it was cancelled')
s = scene('All it left', label=LX, icon=ICON); text(s, 'All it left behind: a *full-size mockup*', 'All it left behind was a full-size mockup')
s = scene('But its radar', label=LX, icon=ICON); img(s, 'yf12c_museum', 'Radar and missile *survived*', 'But its radar and missile survived', note=('YF-12', 43.0))
img(s, 'sr71_flight', 'Cousin of the *SR-71*', 'the interceptor cousin of the SR-71')
s = scene('The Rapier never flew', label=LX, icon=ICON); img(s, 'xf108_bw', 'The Rapier *never flew*', 'The Rapier never flew')
img(s, 'yf12c_flight', 'Its weapons *did*', 'its weapons did')
END = 51.0

def frame(t):
    i = max(k for k in range(len(SC)) if SC[k].t0 <= t) if t >= SC[0].t0 else 0
    sc = SC[i]
    if sc.kind == 'intro': return render_intro(sc, t)
    if sc.kind == 'hub': return render_hub(HUB, sc.kw['idx'], sc.t0, t)
    return render_content(sc, t, sc.kw.get('label'), sc.kw.get('icon'))

if __name__ == '__main__':
    out = sys.argv[1]
    if len(sys.argv) > 2:  # stills
        for tt in sys.argv[2:]: frame(float(tt)).save(f'{J}/qa/s2_{tt}.png')
        sys.exit()
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-nostdin', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-i', f'{J}/audio/vo.mp3', '-filter_complex', '[1:a]atrim=0:%f,loudnorm=I=-14:TP=-1.5:LRA=11[a]' % END,
                           '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
                           '-c:a', 'aac', '-b:a', '192k', '-t', str(END), '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for f in range(int(END * FPS)): ff.stdin.write(frame(f / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print('done')
