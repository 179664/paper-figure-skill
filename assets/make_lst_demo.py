import sys, numpy as np
sys.path.insert(0, '/home/hatch/workspace/custom-skills/paper_figure/assets')
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from paper_fig_style import apply_journal_style, DAY_NIGHT, LANDCOVER_BOX, get_figsize, save_figure, place_legend_outside
apply_journal_style()
rng = np.random.default_rng(7)
fig = plt.figure(figsize=get_figsize(2,0.62))
gs = fig.add_gridspec(1, 3, width_ratios=[1,1,1.15], wspace=0.28)
for i, site in enumerate(['SDQ','YK']):
    ax = fig.add_subplot(gs[0,i])
    for grp, bias in [('day',1.2),('night',-0.8)]:
        x = rng.normal(292, 14, 420); y = x + bias + rng.normal(0, 2.6, 420)
        ax.scatter(x, y, s=5, alpha=0.55, color=DAY_NIGHT[grp], label=grp.capitalize())
        b, a = np.polyfit(x, y, 1)
        xs = np.array([245,335]); ax.plot(xs, a+b*xs, color=DAY_NIGHT[grp], lw=1.1)
    ax.plot([240,340],[240,340],'k-',lw=1)
    ax.set_xlim(240,340); ax.set_ylim(240,340)
    ax.set_xlabel('in-situ LST (K)'); 
    if i==0: ax.set_ylabel('FY-4A LST (K)')
    ax.text(0.04,0.96,'Day / Night\nRMSE 2.3 / 2.6 K\nr 0.99 / 0.99\nN 420 / 420',transform=ax.transAxes,va='top',fontsize=8)
    ax.text(0.5,-0.16,f'({chr(97+i)}) {site}',transform=ax.transAxes,ha='center',fontsize=10,weight='bold')
ax = fig.add_subplot(gs[0,2])
types=['Cropland','Forest','Grassland','Barren']
for j,t in enumerate(types):
    for k,(mu,alpha) in enumerate([(2.2,0.45),(1.5,1.0)]):
        data = rng.normal(mu+j*0.7, 0.9, 120)
        bp = ax.boxplot([data], positions=[j*2+k*0.75], widths=0.6, patch_artist=True,
                        medianprops=dict(color='black'), flierprops=dict(marker='o',markersize=2.5,markerfacecolor='grey',markeredgecolor='none'))
        bp['boxes'][0].set_facecolor(LANDCOVER_BOX[j]); bp['boxes'][0].set_alpha(alpha)
        ax.plot(j*2+k*0.75, data.mean(), 'ro', ms=3.5)
ax.set_xticks([j*2+0.375 for j in range(4)]); ax.set_xticklabels(types, fontsize=8, rotation=18, ha='right')
ax.set_ylabel('RMSE (K)'); ax.grid(axis='y', ls=':', alpha=0.6)
ax.set_xlabel('Landcover type')
ax.text(0.5,-0.16,'(c) Day: Before & After Correction',transform=ax.transAxes,ha='center',fontsize=10,weight='bold')
fig.suptitle('LST validation figure set (synthetic demo data)', fontsize=11, weight='bold', y=1.0)
save_figure(fig,'/home/hatch/workspace/custom-skills/paper_figure/assets/lst_style_demo')
print('saved')
