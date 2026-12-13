import os,time
while not os.path.exists("go"): time.sleep(5)
import sys, json, subprocess, os, numpy as np, soundfile as sf
from multiprocessing import Pool
sys.path.insert(0,'.'); import scenes11 as m
FPS=30; LEAD=0.3; TAIL=0.5; os.makedirs('out',exist_ok=True)
meta=json.load(open('audio/meta.json')); ids=sorted(meta)
def go(sid):
    f=f'out/{sid}.mp4'
    if os.path.exists(f): return sid
    d=meta[sid]['dur']; n=int(round((LEAD+d+TAIL)*FPS)); tmp=f'out/{sid}.tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','30','-i','-','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE)
    for i in range(n):
        t=i/FPS-LEAD; u=min(max(t/d,0),1); p.stdin.write(m.frame(sid,max(t,0),u).tobytes())
    p.stdin.close(); p.wait(); os.rename(tmp,f); return sid
if __name__=='__main__':
    with Pool(2) as pool:
        for s in pool.imap_unordered(go,ids): print(s,flush=True)
    sr=meta[ids[0]]['sr']; ch=[]
    for sid in ids:
        x,_=sf.read(f'audio/{sid}.wav'); ch+=[np.zeros(int(LEAD*sr)),x,np.zeros(int(TAIL*sr))]
    sf.write('out/audio.wav',np.concatenate(ch),sr)
    open('out/list.txt','w').write("".join(f"file '{s}.mp4'\n" for s in ids))
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i','out/list.txt','-i','out/audio.wav','-c:v','copy','-c:a','aac','-b:a','160k','-shortest','Linux_Disks_Archives_and_Cron_for_Beginners_Full_Guide.mp4'])
    print('ALLDONE')
