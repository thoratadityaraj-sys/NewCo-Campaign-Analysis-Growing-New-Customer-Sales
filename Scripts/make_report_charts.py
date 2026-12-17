# Recreates the report charts from the workbook. Run from the repo root: python scripts/make_report_charts.py
# Requires: pip install pandas openpyxl matplotlib
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, pandas as pd, numpy as np
d=pd.read_excel('data/Campaign_Data_Week1_Analysis_with_Followup_Answers.xlsx','Raw_Data'); d.columns=['id','camp','ch','cust','conv','time','sales']
G,GR,INK,MU='#1E6B45','#A3ABA6','#1F2A24','#5B6660'
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#C9D0CB','text.color':INK,'axes.labelcolor':MU,'xtick.color':MU})
out='images/'
def fin(ax,fn,title):
    ax.set_yticks([]); ax.set_title(title,loc='left',fontsize=13,fontweight='bold',pad=14); plt.tight_layout(); plt.savefig(out+fn,dpi=200); plt.close()
chs=['Email','Instagram','Web Banner']; n=d[d.cust=='New']
fig,ax=plt.subplots(figsize=(7,4)); x=np.arange(3); w=.38
for i,(cp,c) in enumerate([('A',G),('B',GR)]):
    v=[n[(n.camp==cp)&(n.ch==ch)].sales.sum() for ch in chs]; ax.bar(x+(i-.5)*w,v,w-.03,color=c,label=f'Campaign {cp}')
    for xi,vi in zip(x+(i-.5)*w,v): ax.text(xi,vi+30,f'${vi:,.0f}',ha='center',fontsize=10)
ax.set_xticks(x,chs); ax.legend(frameon=False,loc='upper right'); fin(ax,'chart1_new_customer_sales_by_channel.png','New-customer sales by channel and campaign ($)')
fig,ax=plt.subplots(figsize=(7,4))
for i,cp in enumerate('AB'):
    nv=d[(d.camp==cp)&(d.cust=='New')].sales.sum(); ev=d[(d.camp==cp)&(d.cust=='Existing')].sales.sum()
    ax.bar(i,nv,.55,color=G,label='New customers' if i==0 else None); ax.bar(i,ev,.55,bottom=nv+40,color=GR,label='Existing customers' if i==0 else None)
    ax.text(i,nv/2,f'${nv:,.0f}',ha='center',va='center',color='white',fontsize=10); ax.text(i,nv+40+ev/2,f'${ev:,.0f}',ha='center',va='center',color=INK,fontsize=10)
    ax.text(i,nv+ev+150,f'Total ${nv+ev:,.0f}\n{nv/(nv+ev):.0%} from new',ha='center',fontsize=10)
ax.set_xticks([0,1],['Campaign A','Campaign B']); ax.set_ylim(0,10500); ax.legend(frameon=False,loc='upper left'); fin(ax,'chart2_sales_new_vs_existing.png','Total sales by customer type ($)')
fig,ax=plt.subplots(figsize=(7,4)); v=[n[n.ch==ch].conv.mean() for ch in chs]; ax.bar(chs,v,.55,color=G)
for i,vi in enumerate(v): ax.text(i,vi+.015,f'{vi:.0%}',ha='center',fontsize=10)
fin(ax,'chart3_new_customer_conversion_by_channel.png','New-customer conversion rate by channel')
fig,ax=plt.subplots(figsize=(7,4)); bands=[(0,30,'<30s'),(30,60,'30-60s'),(60,90,'60-90s'),(90,120,'90-120s'),(120,999,'120s+')]
v=[d[(d.time>=a)&(d.time<b)].conv.mean() for a,b,_ in bands]; cnt=[((d.time>=a)&(d.time<b)).sum() for a,b,_ in bands]
ax.bar([l for *_,l in bands],v,.55,color=[GR,GR,G,G,G])
for i,(vi,c) in enumerate(zip(v,cnt)): ax.text(i,vi+.015,f'{vi:.0%}\n(n={c})',ha='center',fontsize=9)
ax.set_ylim(0,1.2); fin(ax,'chart4_conversion_by_time_on_site.png','Conversion rate by time on site (all 500 interactions)')
