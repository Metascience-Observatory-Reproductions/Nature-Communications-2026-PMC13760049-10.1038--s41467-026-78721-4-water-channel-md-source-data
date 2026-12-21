# Usage: python screen/scan_np_fast.py 5000  (needs sources/41467_2026_78721_MOESM9_ESM.xlsx). Output: screen/scan_np_fast_seeds0-5000.txt
# First-difference cross-correlation of every long workbook column with NumPy legacy streams
# (standard normal, even and odd alignment, and uniform), seeds 0..N. Prints hits with |r|>0.6.
import openpyxl, numpy as np, sys
from numpy.fft import rfft, irfft
wb=openpyxl.load_workbook(str(__import__('pathlib').Path(__file__).resolve().parents[1]/'sources'/'41467_2026_78721_MOESM9_ESM.xlsx'),data_only=True)
cols=[]
for ws in wb:
    grid=[list(r) for r in ws.iter_rows(values_only=True)]
    ncol=max(len(r) for r in grid)
    for c in range(ncol):
        vals=[float(r[c]) for r in grid if c<len(r) and isinstance(r[c],(int,float)) and not isinstance(r[c],bool)]
        if len(vals)>=40: cols.append((ws.title,openpyxl.utils.get_column_letter(c+1),np.array(vals)))
L=20000; nfft=1<<int(np.ceil(np.log2(L+5000)))
pre=[]
for sh,cl,x in cols:
    d=np.diff(x)[:4000]; d=d-d.mean()
    if np.std(d)==0: continue
    d=d/np.linalg.norm(d); pre.append((sh,cl,len(x),len(d),np.conj(rfft(d,nfft))))
best={}
N=int(sys.argv[1])
for s in range(N+1):
    rs=np.random.RandomState(s); ze=rs.standard_normal(L)
    rs=np.random.RandomState(s); rs.random_sample(1); zo=rs.standard_normal(L)
    u=np.random.RandomState(s).random_sample(L)
    for nm,z in (('normal:even',ze),('normal:odd',zo),('uniform',u)):
        dz=np.diff(z); Fz=rfft(dz,nfft); cs=np.concatenate([[0],np.cumsum(dz**2)])
        for sh,cl,n,m,Fd in pre:
            cc=irfft(Fz*Fd,nfft)[:len(dz)-m+1]
            cc=cc/np.sqrt(cs[m:]-cs[:-m])[:len(cc)]
            k=int(np.argmax(np.abs(cc))); r=float(cc[k])
            if abs(r)>best.get((sh,cl),(0,))[0]: best[(sh,cl)]=(abs(r),nm,s,k,n)
            if abs(r)>0.6 and m>=100: print('HIT',sh,cl,nm,'seed',s,'offset',k,'r=%.3f'%r,'n',n,flush=True)
    if s%500==0: print('done seed',s,flush=True)
for key,v in sorted(best.items(),key=lambda kv:-kv[1][0]): print(key,'|r|=%.3f'%v[0],v[1],'seed',v[2],'offset',v[3],'n',v[4])
