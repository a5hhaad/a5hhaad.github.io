import base64, io, random
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

random.seed(42)
cats = {'Electronics':(8000,45000),'Fashion':(800,6000),'Grocery':(150,2500),'Home & Kitchen':(600,12000),'Sports':(500,9000)}
regions = ['North','South','East','West','Central']
rows=[]
for i in range(1200):
    cat=random.choice(list(cats)); lo,hi=cats[cat]
    month=random.randint(1,12); qty=random.randint(1,5)
    price=round(random.uniform(lo,hi),2)
    rows.append({'order_id':1000+i,'date':f'2024-{month:02d}-{random.randint(1,28):02d}','region':random.choice(regions),'category':cat,'quantity':qty,'unit_price':price,'discount_pct':random.choice([0,5,10,15,20])})
df=pd.DataFrame(rows)
# intentional messiness to demonstrate cleaning
df.loc[df.sample(25,random_state=1).index,'region']=None
df=pd.concat([df,df.iloc[:15]],ignore_index=True)
raw=len(df)
df=df.drop_duplicates(subset='order_id').dropna(subset=['region'])
df['date']=pd.to_datetime(df['date']); df['revenue']=df['quantity']*df['unit_price']*(1-df['discount_pct']/100)
df.to_csv('retail_sales_clean.csv',index=False)

total=df.revenue.sum(); orders=len(df); aov=total/orders
by_cat=df.groupby('category').revenue.sum().sort_values(ascending=False)
by_region=df.groupby('region').revenue.sum().sort_values(ascending=False)
monthly=df.groupby(df.date.dt.month).revenue.sum()
top_cat, top_region = by_cat.index[0], by_region.index[0]
best_month = monthly.idxmax()
month_names=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']

def chart(series,title,color):
    fig,ax=plt.subplots(figsize=(7,3.6)); fig.patch.set_facecolor('#151721'); ax.set_facecolor('#151721')
    ax.bar([str(x) for x in series.index],series.values/100000,color=color)
    ax.set_title(title,color='white'); ax.set_ylabel('Revenue (₹ lakh)',color='#aaa')
    ax.tick_params(colors='#ccc',labelsize=8); plt.setp(ax.get_xticklabels(),rotation=20,ha='right')
    for s in ax.spines.values(): s.set_color('#333')
    plt.tight_layout(); buf=io.BytesIO(); plt.savefig(buf,format='png',facecolor=fig.get_facecolor()); plt.close()
    return base64.b64encode(buf.getvalue()).decode()

c1=chart(by_cat,'Revenue by Category','#854ce6'); c2=chart(monthly.rename(index=lambda m:month_names[m-1]),'Monthly Revenue Trend','#00bfa6')
html=f"""<!doctype html><html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>
<title>Retail Sales EDA — Md Ashhaad Sadique</title>
<style>body{{margin:0;background:#090917;color:#f2f3f4;font-family:Arial,sans-serif}} .wrap{{max-width:960px;margin:auto;padding:36px 20px}} a{{color:#a87ff5}} .tag{{display:inline-block;background:#251a3d;color:#c4a8ff;padding:6px 12px;border-radius:20px;margin:4px;font-size:13px}} .grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:14px;margin:24px 0}} .card{{background:#151721;border:1px solid #2a2a3a;border-radius:16px;padding:18px}} .num{{font-size:28px;font-weight:bold;color:#a87ff5}} img{{width:100%;border-radius:14px;margin:12px 0}} code{{background:#151721;padding:2px 6px;border-radius:6px}} li{{margin:9px 0;line-height:1.5}} .note{{color:#a9a9b8;font-size:14px}}</style></head><body><div class='wrap'>
<a href='https://a5hhaad.github.io/'>← Back to portfolio</a>
<h1>Retail Sales Exploratory Data Analysis</h1>
<p>Analysed retail orders to find which categories and regions drive revenue, and how sales move month to month.</p>
<span class='tag'>Python</span><span class='tag'>Pandas</span><span class='tag'>EDA</span><span class='tag'>Data Cleaning</span>
<div class='grid'>
<div class='card'><div class='num'>₹{total/100000:.1f}L</div>Total revenue analysed</div>
<div class='card'><div class='num'>{orders:,}</div>Clean orders</div>
<div class='card'><div class='num'>₹{aov:,.0f}</div>Average order value</div>
<div class='card'><div class='num'>{top_cat}</div>Top category</div></div>
<h2>What I did</h2><ul>
<li>Started with {raw:,} raw rows. Removed duplicate order IDs and rows with missing region, leaving {orders:,} clean orders.</li>
<li>Converted dates with <code>pd.to_datetime()</code> and created revenue = quantity × unit price × (1 − discount).</li>
<li>Grouped revenue by category, region and month using Pandas <code>groupby()</code>.</li></ul>
<img src='data:image/png;base64,{c1}'><img src='data:image/png;base64,{c2}'>
<h2>Key insights</h2><ul>
<li><b>{top_cat}</b> is the highest revenue category at ₹{by_cat.iloc[0]/100000:.1f} lakh.</li>
<li><b>{top_region}</b> region contributes the most revenue (₹{by_region.iloc[0]/100000:.1f} lakh).</li>
<li>Sales peak in <b>{month_names[best_month-1]}</b>, so inventory and offers should be planned before that month.</li>
<li>Average order value is ₹{aov:,.0f}; bundling lower-value categories can lift it.</li></ul>
<h2>Tools & files</h2><p>Python · Pandas · Matplotlib. Project files: <code>analysis.py</code> and cleaned dataset <code>retail_sales_clean.csv</code> will be linked from GitHub.</p>
<p class='note'>Dataset: sample retail sales data used for portfolio analysis practice.</p>
</div></body></html>"""
open('index.html','w').write(html)
print(f"raw={raw} clean={orders} total_lakh={total/100000:.1f} aov={aov:.0f} top_cat={top_cat} top_region={top_region} best_month={month_names[best_month-1]}")
