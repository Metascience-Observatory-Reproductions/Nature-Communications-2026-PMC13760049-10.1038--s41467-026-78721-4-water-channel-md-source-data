# Usage: python screen/scan_prewhite.py 500  (needs sources/41467_2026_78721_MOESM9_ESM.xlsx). Output: screen/scan_prewhite_seeds0-500.txt
# AR(1)-prewhitened version of the column scan: e[i] = x[i] - phi x[i-1] with phi the column's lag-1
# autocorrelation, then first-difference cross-correlation with NumPy legacy normal streams.
import openpyxl, numpy as np, sys
from numpy.fft import rfft, irfft
wb=openpyxl.load_workbook(str(__import__('pathlib').Path(__file__).resolve().parents[1]/'sources'/'41467_2026_78721_MOESM9_ESM.xlsx'),data_only=True)
cols=[]
for ws in wb:
    grid=[list(r) for r in ws.iter_rows(values_only=True)]
    ncol=max(len(r) for r in grid)
    for c in range(ncol):
        vals=[float(r[c]) for r in grid if c<len(r) and isinstance(r[c],(int,float)) and not isinstance(r[c],bool)]
        if len(vals)>=100: cols.append((ws.title,openpyxl.utils.get_column_letter(c+1),np.array(vals)))
L=20000; nfft=1<<int(np.ceil(np.log2(L+5000)))
pre=[]
for sh,cl,x in cols:
    if np.std(x)==0: continue
    phi=np.corrcoef(x[:-1],x[1:])[0,1]
    e=x[1:]-phi*x[:-1]
    d=np.diff(e)[:4000]; d=d-d.mean()
    if np.std(d)==0: continue
    d=d/np.linalg.norm(d); pre.append((sh,cl,len(x),len(d),phi,np.conj(rfft(d,nfft))))
best={}
seeds=list(range(0,int(sys.argv[1])+1))
for s in seeds:
    rs=np.random.RandomState(s); ze=rs.standard_normal(L)
    rs=np.random.RandomState(s); rs.random_sample(1); zo=rs.standard_normal(L)
    for nm,z in (('normal:even',ze),('normal:odd',zo)):
        dz=np.diff(z); Fz=rfft(dz,nfft); cs=np.concatenate([[0],np.cumsum(dz**2)])
        for sh,cl,n,m,phi,Fd in pre:
            cc=irfft(Fz*Fd,nfft)[:len(dz)-m+1]
            cc=cc/np.sqrt(cs[m:]-cs[:-m])[:len(cc)]
            k=int(np.argmax(np.abs(cc))); r=float(cc[k])
            if abs(r)>best.get((sh,cl),(0,))[0]: best[(sh,cl)]=(abs(r),nm,s,k,n,phi)
for key,v in sorted(best.items(),key=lambda kv:-kv[1][0]): print(key,'|r|=%.3f'%v[0],v[1],'seed',v[2],'offset',v[3],'n',v[4],'lag1 %.2f'%v[5])
