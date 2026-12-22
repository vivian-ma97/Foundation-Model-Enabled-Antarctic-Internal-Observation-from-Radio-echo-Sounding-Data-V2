"""Reproduce the AGAP–GAMBIT figure using a CReSIS MAT frame, NumPy, SciPy and Matplotlib."""
import sys, json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np,scipy.io as io
from pathlib import Path
file=Path(sys.argv[1])
m=io.loadmat(file,squeeze_me=True,struct_as_record=False)
r=m['param_csarp']
assert r.season_name=='2009_Antarctica_TO_Gambit' and r.radar_name=='mcrds'
lat,lon=m['Latitude'],m['Longitude']
a,b=np.deg2rad(lat),np.deg2rad(lon)
phi=(a[:-1]+a[1:])/2
e2=6.69437999014e-3
R=6378137 / np.sqrt(1-e2*np.sin(phi)**2)
M=R*(1-e2)/(1-e2*np.sin(phi)**2)
x=np.r_[0,np.cumsum(np.hypot(M*np.diff(a),R*np.cos(phi)*np.diff(b)))]/1000
z=10*np.log10(m['Data'])
t=m['Time']*1e6
s=m['Surface']*1e6
bed=m['Bottom']*1e6

assert file.name=='Data_img_02_20090109_04_019.mat'
assert len(x)==1617 and np.all(np.diff(x)>0)
out=Path(__file__).resolve().parents[1]
p=out/'assets'
def bounds(vals):
    mid=(vals[1:]+vals[:-1])*.5
    return np.r_[2*vals[0]-mid[0],mid,2*vals[-1]-mid[-1]]
# Display a time window, with fixed log limits across traces. Keep missing picks missing.
top,base=0.,45.
mask=(t>=top-0.05)&(t<=base+.05)
fig=plt.figure(figsize=(16.17,4.45),dpi=120,facecolor='white')
ax=fig.add_axes([0,0,1,1])
ax.pcolormesh(bounds(x),bounds(t[mask]),z[mask],vmin=-146,vmax=-84,cmap='Greys',shading='flat',antialiased=False)
ax.set(xlim=(0,x[-1]),ylim=(base,top))
ax.axis('off')
fig.savefig(p/'gambit-019.png',dpi=120,facecolor='white',metadata={'Title':'AGAP-GAMBIT | MCRDS | 20090109_04_019'})
ax.plot(x,s,lw=1.45,color='#18749d')
ax.plot(x,bed,lw=1.55,color='#cd401b')
ax.set_position([.065,.17,.916,.79])
ax.axis('on')
ax.set_yticks(range(0,46,10))
ax.set_xticks(range(0,46,5))
ax.tick_params(labelsize=12,length=3,color='#54504c',labelcolor='#27241f')
ax.set_xlabel('Along-track distance (km)',fontsize=13,labelpad=6)
ax.set_ylabel('Two-way travel time (µs)',fontsize=13,labelpad=9)
for spine in ax.spines.values():spine.set_color('#c0beb8')
fig.savefig(p/'gambit-019-picks.png',dpi=120,facecolor='white',metadata={'Title':'AGAP-GAMBIT | File picks | 20090109_04_019'})
def clean(arr,digits):
    return [round(float(n),digits) if np.isfinite(n) else None for n in arr]
doc={'id':'20090109_04_019','km':clean(x,5),'surface':clean(s,3),'bed':clean(bed,3),'lat':clean(lat,5),'lon':clean(lon,5)}
(out/'catalog'/'gambit-019.json').write_bytes((json.dumps(doc,separators=(',',':'),allow_nan=False)+'\n').encode('utf8'))
print('Distance (km)',x[-1], 'valid bed returns', np.isfinite(bed).sum())
