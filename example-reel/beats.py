import librosa, numpy as np, json, sys
y,sr=librosa.load(sys.argv[1],sr=22050)
tempo,beats=librosa.beat.beat_track(y=y,sr=sr,units="time",start_bpm=120)
rms=librosa.feature.rms(y=y)[0]; t=librosa.times_like(rms,sr=sr)
loud=(rms-rms.min())/(np.ptp(rms) or 1)
dur=librosa.get_duration(y=y,sr=sr)
json.dump({"duration":dur,"bpm":float(np.atleast_1d(tempo)[0]),"beats":beats.round(3).tolist(),
  "loud30":np.interp(np.arange(0,dur,1/30),t,loud).round(3).tolist()},open("audio.json","w"))
print(dur, np.atleast_1d(tempo)[0], len(beats), beats[:6])
