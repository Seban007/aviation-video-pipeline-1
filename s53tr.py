import json,wave,numpy as np
from faster_whisper import WhisperModel
S='/tmp/claude-0/s/068610786061/scratchpad/jets'
w=wave.open('s53/a16.wav');a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
m=WhisperModel("small.en",device="cpu",compute_type="int8")
segs,_=m.transcribe(a,word_timestamps=True,beam_size=5)
out=[]
for s in segs:
    out.append({"s":s.start,"e":s.end,"t":s.text.strip(),"w":[[x.word,x.start,x.end] for x in s.words]})
    print(f"[{s.start:7.2f}-{s.end:7.2f}] {s.text.strip()}",flush=True)
json.dump(out,open('s53/words.json','w'))
