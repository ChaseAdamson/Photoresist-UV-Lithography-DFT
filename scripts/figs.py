import sys; sys.path.insert(0,'.')
from spec import uv, uvcurve, ir
import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.offsetbox import OffsetImage, AnnotationBbox
import matplotlib.image as mpimg
import os
M=os.environ.get('MOL_IMG','mol/')+'/'; M4=os.environ.get('MOL_IMG4','mol4/')+'/'  # rendered molecule pictures
V='#5A3FC0'; O='#B4561A'; T='#2E7D74'; G='#555555'; INK='#17203A'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.edgecolor':'#888','axes.labelcolor':INK,'xtick.color':INK,'ytick.color':INK,'axes.spines.top':False,'axes.spines.right':False})
def scheme(name, items, w=11, h=2.6):
    # items: list of ('img',path,label) or ('txt',text) or ('arr',label)
    fig=plt.figure(figsize=(w,h),dpi=200); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,w); ax.set_ylim(0,h); ax.axis('off')
    widths=[2.5 if k[0]=='img' else (1.1 if k[0]=='arr' else 0.25+0.11*len(k[1])) for k in items]
    sc=min(1,(w-0.3)/sum(widths)); x=(w-sum(widths)*sc)/2
    for k,wd in zip(items,widths):
        wd*=sc; cx=x+wd/2
        if k[0]=='img':
            im=mpimg.imread(k[1]); z=min(wd*1.0*72/im.shape[1], h*0.78*72/im.shape[0])
            ax.add_artist(AnnotationBbox(OffsetImage(im,zoom=z),(cx,h*0.58),frameon=False))
            ax.text(cx,0.22,k[2],ha='center',va='center',fontsize=11,fontweight='bold',color=INK)
        elif k[0]=='arr':
            ax.annotate('',xy=(x+wd-0.1,h*0.55),xytext=(x+0.1,h*0.55),arrowprops=dict(arrowstyle='-|>',color=V,lw=2.2,mutation_scale=18))
            ax.text(cx,h*0.55+0.25,k[1],ha='center',va='bottom',fontsize=9.5,color=V,fontweight='bold')
        else:
            ax.text(cx,h*0.55,k[1],ha='center',va='center',fontsize=13,color=INK,fontweight='bold')
        x+=wd
    fig.savefig(name+'.png',facecolor='white'); plt.close(fig)
P='B_uv_tddft/'
def uvplot(name, series, lines, title):
    lam=np.linspace(160,450,800)
    fig,ax=plt.subplots(figsize=(7.5,4.2),dpi=200)
    for lab,pat,col,ls in series:
        st=uv(P+pat); y=uvcurve(st,lam); ax.plot(lam,y,color=col,lw=2,ls=ls,label=lab)
    for l in lines:
        ax.axvline(l,color=G,lw=1,ls=':'); ax.text(l+2,ax.get_ylim()[1]*0.97,f'{l} nm',fontsize=9,color=G,va='top')
    ax.set_xlabel('Wavelength (nm)'); ax.set_ylabel('Absorption (summed f, broadened)'); ax.set_xlim(160,450); ax.set_ylim(bottom=0)
    ax.legend(frameon=False); ax.set_title(title,fontsize=11,loc='left',color=INK)
    fig.tight_layout(); fig.savefig(name+'.png',facecolor='white'); plt.close(fig)
def irplot(name, series, marks):
    x=np.linspace(400,4000,4000)
    fig,axs=plt.subplots(len(series),1,figsize=(7.5,2.3*len(series)),dpi=200,sharex=True)
    for ax,(lab,pat,col),mk in zip(axs,series,marks):
        f,i=ir(pat); y=sum(ii*10/np.pi/((x-ff)**2+10**2) for ff,ii in zip(f,i))
        ax.plot(x,y,color=col,lw=1.5); ax.set_ylim(0,y.max()*1.25); ax.set_yticks([])
        ax.text(0.01,0.92,lab,transform=ax.transAxes,fontsize=11,fontweight='bold',color=col,va='top')
        for v,t in mk:
            j=np.argmin(abs(x-v)); ax.annotate(f'{t}\n{v} cm⁻¹',(v,y[j]),xytext=(v,y[j]+y.max()*0.08),ha='center',fontsize=8.5,color=INK)
        ax.set_ylabel('IR intensity')
    axs[-1].set_xlim(4000,400); axs[-1].set_xlabel('Wavenumber (cm⁻¹), scaled by 0.96')
    fig.tight_layout(); fig.savefig(name+'.png',facecolor='white'); plt.close(fig)
A='A_gas_optfreq/'
scheme('fig_365_scheme',[('img',M+'dnq.png','DNQ'),('arr','1 · light, −N₂'),('img',M+'carbene.png','carbene'),('arr','2 · ring shrinks'),('img',M+'ketene.png','ketene'),('arr','3 · + H₂O'),('img',M+'indene_acid.png','indene acid'),('arr','4 · + OH⁻, −H₂O'),('img',M+'indene_anion.png','carboxylate⁻')],w=12,h=2.2)
irplot('fig_365_ir',[('DNQ (before exposure)',A+'01*/*.log',O),('Indene acid (after exposure)',A+'02*/*.log',V)],[[(2145,'diazo N₂'),(1658,'C=O')],[(3549,'O–H'),(1743,'acid C=O')]])
uvplot('fig_365_uv',[('DNQ','03*/*.log',O,'-'),('indene acid','04*/*.log',V,'-')],[365],'DNQ absorbs at 365 nm; its product, indene acid, does not')
scheme('fig_248_model',[('img',M+'phost_tboc.png','one unit of the polymer'),('txt','modeled as'),('img',M+'tboc_cresol.png','t-Boc cresol (cap in orange)')],w=8,h=2.6)
uvplot('fig_248_uv',[('TPS⁺ (PAG)','08*/*.log',O,'-'),('t-Boc cresol','11*/*.log',V,'-'),('p-cresol','12*/*.log',T,'--')],[248],'At 248 nm the PAG absorbs; the resin and its product barely do')
scheme('fig_248_bake',[('img',M+'tboc_cresol.png','t-Boc cresol'),('txt','+ H⁺'),('arr','bake'),('img',M+'pcresol.png','p-cresol'),('txt','+ CO₂ + isobutylene + H⁺')],w=11,h=2.4)
scheme('fig_248_dev',[('img',M+'pcresol.png','p-cresol'),('txt','+ OH⁻'),('arr','developer'),('img',M+'cresolate.png','cresolate⁻'),('txt','+ H₂O')],w=9,h=2.4)
scheme('fig_193_model',[('img',M+'ptbma.png','one unit of the polymer'),('txt','modeled as'),('img',M+'tbu_ester.png','t-butyl isobutyrate (cap in orange)')],w=8,h=2.6)
scheme('fig_193_dev',[('img',M+'isobutyric.png','isobutyric acid'),('txt','+ OH⁻'),('arr','developer'),('img',M+'isobutyrate.png','isobutyrate⁻'),('txt','+ H₂O')],w=9,h=2.4)
uvplot('fig_193_uv',[('TPS⁺ (PAG)','08*/*.log',O,'-'),('t-Boc cresol (248 nm resin)','11*/*.log',V,'--'),('t-butyl isobutyrate (193 nm resin)','15*/*.log',T,'-'),('isobutyric acid','16*/*.log','#999999',':')],[193],'At 193 nm the benzene ring absorbs; the acrylate model does not')
print('done')
