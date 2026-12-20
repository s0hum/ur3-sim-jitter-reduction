#!/usr/bin/env python3
"""Limitation figure: 5-class vs per-task 3-class decoders (from results/confound_check*/summary.json).
   python3 scripts/make_confound_figure.py  ->  results/confound_check/fig_5class_vs_3class.{png,svg,pdf}"""
import json, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
B=str(Path.home()/'ur3-sim-jitter-reduction'/'results')+'/'
d={'Executed':json.load(open(B+'confound_check/summary.json')),'Imagined':json.load(open(B+'confound_check_imagined/summary.json'))}
C5,C3='#f47230','#257de0'; TXT,TXT2,GRID='#191919','#666666','#e6e6e6'
def ci(v,seed=0):
    v=np.asarray(v,float); v=v[~np.isnan(v)]
    b=np.random.default_rng(seed).choice(v,(10000,len(v))).mean(1)
    return v.mean(),*np.percentile(b,[2.5,97.5]),len(v)
groups=[]
for task in ('Executed','Imagined'):
    for t,name in (('lr','left / right'),('ff','fists / feet')):
        rows=d[task]['per_subject']
        g=dict(label=f'{task}\n{name}',
               a5=ci([r[t]['acc5_within'] for r in rows]), a3=ci([r[t]['acc3'] for r in rows]),
               ct=ci([r[t]['cross_task_pct'] for r in rows]), p=d[task]['summary'][t]['p_acc'])
        groups.append(g)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.edgecolor':TXT2,'xtick.color':TXT2,'ytick.color':TXT2,'axes.labelcolor':TXT})
fig,(ax1,ax2)=plt.subplots(1,2,figsize=(10,4.3),gridspec_kw=dict(width_ratios=[1.6,1]))
x=np.arange(len(groups)); w=0.34
for off,key,col,lab in ((-w/2-0.01,'a5',C5,'5-class decoder (used in this study)'),(w/2+0.01,'a3',C3,'per-task 3-class decoder')):
    m=[g[key][0] for g in groups]; lo=[g[key][1] for g in groups]; hi=[g[key][2] for g in groups]
    ax1.bar(x+off,m,w,color=col,label=lab,zorder=2)
    ax1.errorbar(x+off,m,yerr=[np.subtract(m,lo),np.subtract(hi,m)],fmt='none',ecolor=TXT,elinewidth=1,capsize=2.5,zorder=3)
    for xi,mi,hii in zip(x+off,m,hi):
        ax1.text(xi,hii+0.015,f'{mi:.2f}',ha='center',va='bottom',fontsize=8,color=TXT)
ax1.axhline(1/3,color=TXT2,lw=1,ls=(0,(4,3)),zorder=1,label='chance (0.33)')
ax1.set_xticks(x); ax1.set_xticklabels([g['label'] for g in groups])
ax1.set_ylim(0,0.8); ax1.set_ylabel('balanced accuracy within the task (3 classes)')
ax1.set_title('A. Accuracy on the held-out test runs',loc='left',fontsize=10,color=TXT)
ax1.legend(frameon=False,fontsize=8,loc='upper right')
m=[g['ct'][0] for g in groups]; lo=[g['ct'][1] for g in groups]; hi=[g['ct'][2] for g in groups]
ax2.bar(x,m,0.55,color=C5,zorder=2)
ax2.errorbar(x,m,yerr=[np.subtract(m,lo),np.subtract(hi,m)],fmt='none',ecolor=TXT,elinewidth=1,capsize=2.5,zorder=3)
for xi,mi,hii in zip(x,m,hi):
    ax2.text(xi,hii+1.2,f'{mi:.0f}%',ha='center',va='bottom',fontsize=8,color=TXT)
ax2.set_xticks(x); ax2.set_xticklabels([g['label'] for g in groups])
ax2.set_ylim(0,75); ax2.set_ylabel('% of cue windows')
ax2.set_title('B. 5-class decoder: cues labeled as the other task',loc='left',fontsize=10,color=TXT)
for ax in (ax1,ax2):
    ax.spines[['top','right']].set_visible(False); ax.grid(axis='y',color=GRID,lw=0.6,zorder=0); ax.tick_params(length=0)
n=groups[0]['a5'][3]
fig.text(0.01,0.01,f'Mean of {n} PhysioNet EEGMMIDB subjects per bar, 95% bootstrap CI over subjects; window-level scores on held-out runs (R11-R14). '
         '\n3-class decoders beat 5-class in every group (paired Wilcoxon p < 1e-11). \nA 3-class decoder cannot confuse the two tasks by construction, '
         'so panel A partly reflects the extra task decision the 5-class decoder must make.',fontsize=7.5,color=TXT2,ha='left',va='bottom')
fig.tight_layout(rect=(0,0.11,1,1))
for ext in ('png','svg','pdf'):
    fig.savefig(B+f'confound_check/fig_5class_vs_3class.{ext}',dpi=300 if ext=='png' else None,facecolor='white')
print([ (g['label'].replace('\n',' '), round(g['a5'][0],3), round(g['a3'][0],3), round(g['ct'][0],1), g['p']) for g in groups])
