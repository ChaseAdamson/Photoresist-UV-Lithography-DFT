import re,glob,numpy as np
import os
P=os.environ.get('G16_RUNS','./')  # folder holding the Gaussian job folders (A_gas_optfreq/, B_uv_tddft/, ...)
def latest(pat): return sorted(glob.glob(P+pat), key=lambda f: re.findall(r'_(\d\d)(\w\w\w)(\d\d)-(\d{4})',f)[0][::-1] if False else f)[-1]
def uv(pat):
    s=open(latest(pat)).read()
    return [(float(e),float(f)) for e,f in re.findall(r'Excited State\s+\d+:\s+\S+\s+([\d.]+) eV\s+[\d.]+ nm\s+f=([\d.]+)',s)]
def uvcurve(st,lam,hw=0.3):
    E=1239.84193/lam; return sum(f*np.exp(-np.log(2)*((E-e)/hw)**2) for e,f in st)
def ir(pat):
    s=open(latest(pat)).read()
    s=s[s.rfind('Harmonic frequencies'):]
    fr=[float(x) for l in re.findall(r'Frequencies --(.*)',s) for x in l.split()]
    it=[float(x) for l in re.findall(r'IR Inten    --(.*)',s) for x in l.split()]
    return np.array(fr)*0.96, np.array(it)
if __name__=='__main__':
    for n,p in [('DNQ','B_uv_tddft/03*/*.log'),('indene','B_uv_tddft/04*/*.log'),('TPS','B_uv_tddft/08*/*.log'),('tBoc','B_uv_tddft/11*/*.log'),('pcresol','B_uv_tddft/12*/*.log')]:
        st=uv(p); print(n,len(st),[round(uvcurve(st,l),4) for l in (365,248,193)])
    f,i=ir('A_gas_optfreq/01*/*.log'); print(f[i.argmax()], f[(f>2000)&(f<2300)])
