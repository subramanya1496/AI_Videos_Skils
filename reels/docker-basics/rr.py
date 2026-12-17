import sys, json, subprocess, os, numpy as np, soundfile as sf
sys.path.insert(0,'.'); import reel_neon as m
k=sys.argv[1]; d0=f'r{k}'; meta=json.load(open(f'{d0}/audio/meta.json'))
FPS=30; LEAD=0.3; TAIL=0.4; os.makedirs(f'{d0}/out',exist_ok=True)
ids=sorted(meta); sr=meta[ids[0]]['sr']; ch=[]
mp={ 'a':'a','b':'b','c':'c','d':'d','e':'e'}
for sid in ids:
    d=meta[sid]['dur']; n=int(round((LEAD+d+TAIL)*FPS)); tmp=f'{d0}/out/{sid}.tmp.mp4'
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p',tmp],stdin=subprocess.PIPE)
    for i in range(n):
        t=i/FPS-LEAD; u=min(max(t/d,0),1); p.stdin.write(m.frame(k,sid,max(t,0),u).tobytes())
    p.stdin.close(); p.wait(); os.rename(tmp,f'{d0}/out/{sid}.mp4')
    x,_=sf.read(f'{d0}/audio/{sid}.wav'); ch+=[np.zeros(int(LEAD*sr)),x,np.zeros(int(TAIL*sr))]
sf.write(f'{d0}/out/audio.wav',np.concatenate(ch),sr)
open(f'{d0}/out/list.txt','w').write("".join(f"file '{s}.mp4'\n" for s in ids))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{d0}/out/list.txt','-i',f'{d0}/out/audio.wav','-c:v','copy','-c:a','aac','-b:a','160k','-shortest',f'Reel{k}.mp4'])
print('done',k)
