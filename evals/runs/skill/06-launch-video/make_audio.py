import asyncio, edge_tts, subprocess, numpy as np, wave
LINES=[(0.2,"Group chat photos never arrive in order."),
(3.4,"Pebble reads the real capture date,"),
(6.1,"and sorts the whole day."),
(9.5,"212 photos, in order, in four seconds."),
(12.3,"Pebble. Sorted by real time.")]
async def go():
    for i,(t,s) in enumerate(LINES):
        await edge_tts.Communicate(s,"en-US-AriaNeural",rate="+20%").save(f"work/v{i}.mp3")
asyncio.run(go())
for i in range(len(LINES)):
    d=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"work/v{i}.mp3"],capture_output=True,text=True).stdout.strip()
    print(i,LINES[i][0],d)
# music: soft pulse + pad
sr=44100;n=sr*15;t=np.arange(n)/sr
m=np.zeros(n)
for k in range(30):
    s=int(k*0.5*sr);L=int(0.25*sr)
    if s+L<n:
        tt=np.arange(L)/sr;m[s:s+L]+=np.sin(2*np.pi*(60+60*np.exp(-tt*25))*tt)*np.exp(-tt*12)*0.9
for k in range(60):
    s=int((k*0.25+0.125)*sr);L=int(0.05*sr)
    if s+L<n: m[s:s+L]+=(np.random.RandomState(k).randn(L))*np.exp(-np.arange(L)/sr*90)*0.08
for f,a in [(220,.10),(277.2,.08),(329.6,.08),(165,.1)]:
    m+=a*np.sin(2*np.pi*f*t)*(0.7+0.3*np.sin(2*np.pi*0.2*t))
m*=np.clip(t,0,1)*np.clip(15-t,0,1.5)/1.5 if False else np.minimum(1,t/0.5)*np.minimum(1,(15-t)/1.2)
m=m/np.abs(m).max()*0.5
w=wave.open("work/music.wav","wb");w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((m*32767).astype('<i2').tobytes());w.close()
cmd=["ffmpeg","-y","-i","work/music.wav"]
for i in range(len(LINES)): cmd+=["-i",f"work/v{i}.mp3"]
fc=""
for i,(t0,_) in enumerate(LINES):
    fc+=f"[{i+1}]aresample=44100,adelay={int(t0*1000)}|{int(t0*1000)},volume=1.6[v{i}];"
fc+="".join(f"[v{i}]" for i in range(len(LINES)))+f"amix=inputs={len(LINES)}:normalize=0[vo];"
fc+="[vo]asplit[vo1][vo2];[0]volume=0.35[mu];[mu][vo2]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=300[duck];[vo1][duck]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,atrim=0:15,apad=whole_dur=15[a]"
cmd+=["-filter_complex",fc,"-map","[a]","-ac","2","-ar","44100","work/audio.wav"]
subprocess.run(cmd,check=True)
