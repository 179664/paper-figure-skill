import sys, json, numpy as np
sys.path.insert(0,'/home/hatch/workspace/custom-skills/paper_figure/assets')
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MplPolygon, Rectangle
from paper_fig_style import apply_journal_style, KOPPEN, get_figsize, save_figure
apply_journal_style(); rng=np.random.default_rng(3)
world=json.load(open('/tmp/world.geojson'))
fig,ax=plt.subplots(figsize=get_figsize(2,0.58))
ax.set_facecolor('#BFE8F5')
for f in world['features']:
    g=f['geometry']; polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    for poly in polys:
        ring=np.array(poly[0])
        ax.add_patch(MplPolygon(ring,closed=True,facecolor='#F2E8C9',edgecolor='#8A8A6A',lw=0.4))
# synthetic sites clustered like reference
clusters=[(-100,40,38,16,7),(10,48,20,14,4),(105,35,9,10,5),(134,-26,11,14,4),(-60,-12,5,10,7),(22,-2,5,12,8)]
xs=[];ys=[]
for cx,cy,n,sx,sy in clusters:
    xs+=list(rng.normal(cx,sx,n)); ys+=list(rng.normal(cy,sy,n))
ax.scatter(xs,ys,s=26,c='#2B2D6E',edgecolors='white',lw=0.5,zorder=5,label='Sites')
for x0,y0,w,h,lab in [(-125,25,55,25,'A'),(-10,36,40,18,'B'),(85,20,45,25,'C'),(112,-40,42,28,'D')]:
    ax.add_patch(Rectangle((x0,y0),w,h,fill=False,ec='red',ls='--',lw=1.1,zorder=6))
    ax.text(x0+2,y0+h-4,lab,fontsize=13,weight='bold',zorder=7)
ax.set_xlim(-180,180); ax.set_ylim(-60,85)
ax.set_xticks(range(-150,181,30)); ax.set_xticklabels([f'{abs(v)}°W' if v<0 else (f'{v}°E' if v>0 else '0°') for v in range(-150,181,30)],fontsize=8)
ax.set_yticks(range(-60,91,30)); ax.set_yticklabels([f'{abs(v)}°S' if v<0 else f'{v}°N' for v in range(-60,91,30)],fontsize=8)
ax.grid(ls=':',color='white',alpha=0.7)
ax.legend(loc='lower left',fontsize=9,framealpha=0.9)
ax.set_title('Global site distribution (synthetic demo data)',fontsize=12,weight='bold')
save_figure(fig,'/home/hatch/workspace/custom-skills/paper_figure/assets/global_sites_demo')
print('saved')
