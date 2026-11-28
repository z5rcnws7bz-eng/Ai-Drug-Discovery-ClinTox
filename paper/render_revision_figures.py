"""Replot saved results for the revised manuscript; no model retraining."""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / 'results'
F = ROOT / 'figures'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,
                     'axes.spines.right':False,'axes.titleweight':'bold','savefig.facecolor':'white'})
C=['#245B8F','#9D2235']

def save(fig,name):
    fig.savefig(F/name,dpi=300,bbox_inches='tight',pad_inches=.12)
    plt.close(fig)

def crop_white(path):
    im=Image.open(path).convert('RGB')
    box=ImageChops.difference(im,Image.new('RGB',im.size,'white')).getbbox()
    return im.crop(box)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--ribbon-side',type=Path,required=True)
    ap.add_argument('--ribbon-top',type=Path,required=True);args=ap.parse_args()
    d=pd.read_csv(R/'dataset_cleaning_sensitivity_summary.csv')
    fig,axs=plt.subplots(1,2,figsize=(7.3,3.0),sharey=True)
    for ax,st in zip(axs,['Random','Scaffold']):
        t=d[d.Validation==st]
        vals=t.AUPRC_mean.to_numpy();errs=t.AUPRC_sd.to_numpy()
        ax.bar([0,1],vals,yerr=errs,color=['#BCCBD8','#245B8F'],width=.58,capsize=4)
        ax.set_xticks([0,1],['Benchmark-faithful','Structure-consistent'],fontsize=8)
        ax.set_title(st,fontsize=10);ax.set_ylim(0,.65)
        for x,y in enumerate(vals):ax.text(x,.61,f'{y:.3f}',ha='center',fontsize=9)
    axs[0].set_ylabel('Average precision')
    fig.tight_layout();save(fig,'revision_curation_ap.png')

    d=pd.read_csv(R/'chirality_sensitivity_summary.csv')
    fig,ax=plt.subplots(figsize=(6.3,2.9))
    for i,st in enumerate(['Random','Scaffold']):
        t=d[d.Validation==st]
        vals=t.AUPRC_mean.to_numpy()
        ax.plot([0,1],vals,'o-',color=C[i],label=st,lw=1.6,ms=6)
        for x,y in enumerate(vals):ax.annotate(f'{y:.3f}',(x,y),xytext=(0,9 if i==0 else -17),textcoords='offset points',ha='center',fontsize=9)
    ax.set_xticks([0,1],['Achiral fingerprints','Chirality-aware fingerprints'])
    ax.set_xlim(-.25,1.25);ax.set_ylim(.40,.51);ax.set_ylabel('Mean average precision')
    ax.legend(frameon=False,loc='upper left',fontsize=8)
    fig.tight_layout();save(fig,'revision_chirality_ap.png')

    d=pd.read_csv(R/'publication_master_locked_test_table.csv')
    fig,axs=plt.subplots(1,2,figsize=(7.3,3.0),sharey=True)
    for ax,model,title in zip(axs,['XGBoost','GINE'],['XGBoost conditional bootstrap','GINE CPU seed distribution']):
        t=d[d.Model==model];vals=t.AUPRC.to_numpy()
        lo=t.AUPRC_CI_low.to_numpy();hi=t.AUPRC_CI_high.to_numpy()
        ax.errorbar([0,1],vals,yerr=np.vstack([vals-lo,hi-vals]),fmt='o',color=C[0] if model=='XGBoost' else C[1],capsize=5,ms=6)
        for x,y in enumerate(vals):ax.annotate(f'{y:.3f}',(x,y),xytext=(9,0),textcoords='offset points',fontsize=9)
        ax.axhline(10/145,color='#777777',ls='--',lw=1)
        ax.set_xticks([0,1],['Random','Scaffold']);ax.set_xlim(-.45,1.55);ax.set_ylim(0,.88)
        ax.set_title(title,fontsize=9)
    axs[0].set_ylabel('Average precision')
    fig.tight_layout();save(fig,'revision_saved_partition_ap.png')

    cpu=pd.read_csv(R/'gine_locked_multiseed_runs.csv')
    mps=pd.read_csv(R/'gine_locked_multiseed_runs_mps_fixedseed.csv')
    fig,axs=plt.subplots(1,2,figsize=(7.3,3.1),sharey=True)
    for ax,d,title in zip(axs,[cpu,mps],['CPU: 21 varying seeds','MPS: 10 repeats at seed 42']):
        for i,st in enumerate(['Random','Scaffold']):
            vals=d[d.Test_Strategy==st].AUPRC.to_numpy();xs=i+np.linspace(-.12,.12,len(vals))
            ax.scatter(xs,vals,s=23,color=C[i],alpha=.8)
            ax.plot([i-.2,i+.2],[vals.mean()]*2,color='#111111',lw=1.5)
            ax.scatter([i],[.0644 if i==0 else .1501],marker='x',s=55,color='#111111',zorder=4)
        ax.set_xticks([0,1],['Random','Scaffold']);ax.set_xlim(-.5,1.5);ax.set_ylim(0,.75)
        ax.set_title(title,fontsize=9)
    axs[0].set_ylabel('Average precision')
    fig.tight_layout();save(fig,'revision_gine_variability.png')

    fig,axs=plt.subplots(1,2,figsize=(8.3,4.8),gridspec_kw={'width_ratios':[1,1.1]})
    for ax,p,title in zip(axs,[args.ribbon_side,args.ribbon_top],['A  Side view','B  View along the channel axis']):
        ax.imshow(crop_white(p));ax.set_axis_off();ax.set_anchor('N');ax.set_title(title,loc='left',fontsize=10,pad=12)
    fig.suptitle('hERG potassium channel   PDB 5VA2',fontsize=13,fontweight='bold',y=.99)
    fig.text(.5,.055,'Experimental cryo-EM structure; four subunits shown in different colors',ha='center',fontsize=9)
    fig.text(.5,.015,'Proposed future work only; protein structure was not a model input in this study',ha='center',fontsize=9,color='#9D2235')
    fig.subplots_adjust(top=.88,bottom=.13,wspace=.05)
    save(fig,'revision_herg_ribbon_context.png')
    print('Saved five revised figures from existing results and experimental coordinates.')

if __name__=='__main__':main()
