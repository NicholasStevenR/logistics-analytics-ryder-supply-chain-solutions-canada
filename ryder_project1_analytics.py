"""Ryder Supply Chain Solutions Canada -- Project 1: Incoterms & Modal Split | Chart E | Seed 1158"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np, os
NAVY="#1B3A5C"; TEAL="#00897B"; AMBER="#FF8F00"; RED="#C62828"; LGREY="#F5F5F5"; SLATE="#546E7A"
rng = np.random.default_rng(1158)
months_24 = ["Jan Y1","Feb Y1","Mar Y1","Apr Y1","May Y1","Jun Y1","Jul Y1","Aug Y1","Sep Y1","Oct Y1","Nov Y1","Dec Y1",
             "Jan Y2","Feb Y2","Mar Y2","Apr Y2","May Y2","Jun Y2","Jul Y2","Aug Y2","Sep Y2","Oct Y2","Nov Y2","Dec Y2"]
x24 = np.arange(24)
incoterms=["FOB","FCA","DAP","EXW","CPT","CIP"]; shares=[30,24,22,14,7,3]
colors_e=[NAVY,TEAL,AMBER,RED,SLATE,"#5C6BC0"]
fca_trend=np.array([11+(24-11)/23*i+rng.normal(0,0.5) for i in range(24)])
fca_trend[0]=11.0; fca_trend[23]=24.0
fig,(ax1,ax2)=plt.subplots(1,2,figsize=(11.5,4)); fig.patch.set_facecolor(LGREY)
for ax in [ax1,ax2]: ax.set_facecolor(LGREY)
wedges,texts,autotexts=ax1.pie(shares,labels=incoterms,colors=colors_e,autopct='%1.0f%%',startangle=140,
                                wedgeprops=dict(edgecolor='white',linewidth=1.5),textprops=dict(fontsize=8))
for at in autotexts: at.set_color('white'); at.set_fontsize(7); at.set_fontweight('bold')
ax1.set_title("Incoterm Distribution -- Ryder Supply Chain Canada",color=NAVY,fontweight='bold',fontsize=10)
ax2.plot(x24,fca_trend,color=TEAL,marker='o',markersize=3,linewidth=1.8,label='FCA Share')
ax2.axhline(24,color=RED,linestyle='--',linewidth=1.0,alpha=0.7,label='Target 24%')
ax2.fill_between(x24,fca_trend,11,alpha=0.1,color=TEAL)
ax2.set_title("FCA Adoption Trend Over 24 Months",color=NAVY,fontweight='bold',fontsize=10)
ax2.set_xlabel("Month",color=SLATE); ax2.set_ylabel("FCA Share (%)",color=SLATE)
ax2.set_xticks(x24[::3]); ax2.set_xticklabels([months_24[i] for i in range(0,24,3)],rotation=30,ha='right',fontsize=7)
ax2.annotate("Start\n11%",xy=(0,fca_trend[0]),xytext=(2,9.5),fontsize=7,color=NAVY,arrowprops=dict(arrowstyle='->',color=NAVY,lw=0.8))
ax2.annotate("End\n24%",xy=(23,fca_trend[23]),xytext=(20,25.5),fontsize=7,color=TEAL,arrowprops=dict(arrowstyle='->',color=TEAL,lw=0.8))
ax2.legend(fontsize=8); ax2.tick_params(colors=SLATE)
for spine in ax2.spines.values(): spine.set_color('#CCCCCC')
plt.tight_layout(pad=1.5)
out=os.path.join(os.path.dirname(__file__),"chart_p1.png")
plt.savefig(out,dpi=150,bbox_inches='tight',facecolor=LGREY); plt.close(); print(f"Saved: {out}")
