"""原著の公開済み集計値から図を作成する。Word本文は変更しない。"""
from pathlib import Path
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager

ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/'figures'
font_path=Path('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
if font_path.exists():
    font_manager.fontManager.addfont(str(font_path))
    plt.rcParams['font.family']=font_manager.FontProperties(fname=str(font_path)).get_name()
plt.rcParams.update({'font.size':11,'axes.unicode_minus':False,'axes.spines.top':False,
                     'axes.spines.right':False,'savefig.facecolor':'white'})

with (OUT/'figure1_motor_data.csv').open() as f:rows=list(csv.DictReader(f))
means=[float(r['mean_score']) for r in rows]
sd=[float(r['sd']) for r in rows]
fig,ax=plt.subplots(figsize=(6.1,3.2))
ax.bar(range(3),means,yerr=sd,width=.58,color=['#d6d6d6','#999999','#555555'],
       edgecolor='black',linewidth=.7,capsize=5,error_kw={'elinewidth':1})
ax.set_xticks(range(3),[f"{r['group']}\n(n={r['n']})" for r in rows])
ax.set_ylim(0,5);ax.set_yticks(range(6));ax.set_ylabel('投球の評価得点（5段階）')
ax.set_xlabel('スクリーンタイムによる相対的な群分け')
for i,(mean,err) in enumerate(zip(means,sd)):
    ax.text(i,mean+err+.13,f'{mean:.1f}',ha='center',fontsize=11)
ax.yaxis.grid(True,color='#e1e1e1',linewidth=.6);ax.set_axisbelow(True)
fig.tight_layout();fig.savefig(OUT/'figure1_motor.png',dpi=300);plt.close(fig)

with (OUT/'figure2_self_control_data.csv').open() as f:rows=list(csv.DictReader(f))
fig,ax=plt.subplots(figsize=(6.1,3.6))
for i,r in enumerate(rows):
    value,low,high=map(float,[r['r'],r['ci95_low'],r['ci95_high']])
    ax.errorbar(value,i,xerr=[[value-low],[high-value]],fmt='o',color='black',
                markersize=5,capsize=4,linewidth=1.2)
    ax.text(.47,i,f'{value:.2f} [{low:.2f}, {high:.2f}]',va='center',fontsize=9)
ax.axvline(0,color='#777777',linestyle='--',linewidth=.9)
ax.set_yticks(range(len(rows)),[r['indicator'] for r in rows]);ax.invert_yaxis()
ax.set_xlim(-.30,.92);ax.set_xticks([-.2,0,.2,.4])
ax.spines['bottom'].set_bounds(-.30,.45)
ax.set_xlabel('自己制御との相関係数 r（属性調整後）',loc='left')
ax.text(.47,-.7,'r [95%信頼区間]',fontsize=9,va='bottom')
ax.grid(axis='x',color='#e1e1e1',linewidth=.6);ax.set_axisbelow(True)
fig.tight_layout();fig.savefig(OUT/'figure2_self_control.png',dpi=300);plt.close(fig)
print('図1・図2を原著の集計値から作成。新たな統計分析は実施していない。')
