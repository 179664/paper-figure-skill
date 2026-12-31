import sys, numpy as np
sys.path.insert(0,'/home/hatch/workspace/custom-skills/paper_figure/assets')
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from paper_fig_style import apply_journal_style, METHOD_COLOURS, SHAP_BAR, get_figsize, save_figure, place_legend_outside
apply_journal_style(); rng=np.random.default_rng(11)
fig=plt.figure(figsize=get_figsize(2,0.62)); gs=fig.add_gridspec(1,3,width_ratios=[1,1.1,1],wspace=0.3)
ax=fig.add_subplot(gs[0,0])
x=rng.normal(18,13,900); y=x+rng.normal(0,2.8,900)
ax.scatter(x,y,s=4,alpha=0.5,color=METHOD_COLOURS[0])
ax.plot([-20,75],[-20,75],'--',color='grey',lw=1)
ax.set_xlim(-20,75); ax.set_ylim(-20,75)
ax.set_xlabel('Reference LST (°C)'); ax.set_ylabel('Predicted LST (°C)')
ax.text(0.04,0.96,'RMSE=2.733K\nMAE=1.934K\nR²=0.9557\nBias=0.078K',transform=ax.transAxes,va='top',fontsize=8)
ax.text(0.5,-0.16,'(a) Aggregated scatter',transform=ax.transAxes,ha='center',fontsize=10,weight='bold')
ax=fig.add_subplot(gs[0,1])
types=['Forest\n(IGBP 4)','Savannas\n(IGBP 8)','Grasslands\n(IGBP 10)','Croplands\n(IGBP 12)']
for m in range(4):
    vals=2.0+m*0.35+rng.normal(0,0.25,4)
    ax.bar(np.arange(4)+(m-1.5)*0.19, vals, width=0.18, color=METHOD_COLOURS[m],
           yerr=0.7, error_kw=dict(lw=0.8,capsize=2), label=f'Method {m+1}')
ax.set_xticks(range(4)); ax.set_xticklabels(types,fontsize=7,rotation=16,ha='right')
ax.set_ylabel('RMSE (K)'); _leg=place_legend_outside(ax,loc='bottom',ncol=4,fontsize=6.5); _leg.set_bbox_to_anchor((0.5,-0.34))
ax.text(0.5,-0.16,'(b) Stratified RMSE',transform=ax.transAxes,ha='center',fontsize=10,weight='bold')
ax=fig.add_subplot(gs[0,2])
feats=['NDBI','NDVI','Land Cover','DEM','Slope']; vals=[2.65,2.05,1.25,0.85,0.45]
ax.barh(feats[::-1], vals[::-1], color=SHAP_BAR, height=0.62)
ax.set_xlabel('mean(|SHAP value|)')
for s in ['top','right']: ax.spines[s].set_visible(False)
ax.text(0.5,-0.16,'(c) SHAP importance',transform=ax.transAxes,ha='center',fontsize=10,weight='bold')
fig.suptitle('DL downscaling figure set (synthetic demo data)',fontsize=11,weight='bold')
save_figure(fig,'/home/hatch/workspace/custom-skills/paper_figure/assets/dl_style_demo')
print('saved')
