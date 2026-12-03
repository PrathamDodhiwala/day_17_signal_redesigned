"""SIGNAL — educational A/B experimentation dashboard. Run: streamlit run app.py"""
import io
import math
from datetime import datetime, timedelta
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="SIGNAL | Experimentation Lab", page_icon="◈", layout="wide", initial_sidebar_state="expanded")

st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');
:root{--ink:#17243e;--muted:#6b7893;--line:#e4e9f3;--purple:#6d5ef8;--teal:#16b8a6}
html,body,.stApp{font-family:'DM Sans',sans-serif!important;color:var(--ink)!important}
.stApp,[data-testid="stAppViewContainer"]{background:#f5f7fc!important}
[data-testid="stHeader"]{background:transparent!important}
[data-testid="stMainBlockContainer"],.block-container{max-width:1400px!important;padding-top:2.25rem!important;padding-bottom:3rem!important}
/* Sidebar: target the actual Streamlit sidebar, not all border wrappers. */
section[data-testid="stSidebar"],section[data-testid="stSidebar"]>div,
section[data-testid="stSidebar"] [data-testid="stSidebarContent"],
section[data-testid="stSidebar"] [data-testid="stVerticalBlock"],
section[data-testid="stSidebar"] [data-testid="stVerticalBlockBorderWrapper"],
section[data-testid="stSidebar"] [data-testid="stElementContainer"],
section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"]{
 background:transparent!important;box-shadow:none!important;border-color:transparent!important;
}
section[data-testid="stSidebar"]{background:#121e38!important;border-right:1px solid #263653!important;min-width:265px!important}
section[data-testid="stSidebar"] [data-testid="stSidebarContent"]{padding-top:2.2rem!important}
section[data-testid="stSidebar"] p,section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] label,section[data-testid="stSidebar"] small,
section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] *{color:#d6e1f8!important}
section[data-testid="stSidebar"] .brand{color:#fff!important;font-size:31px!important;font-weight:800!important;letter-spacing:-.07em}
section[data-testid="stSidebar"] .brand span{color:#9b91ff!important}
section[data-testid="stSidebar"] .brand-sub{color:#91a6cf!important;font-size:10px!important;font-weight:800!important;letter-spacing:.15em;margin-bottom:26px}
section[data-testid="stSidebar"] .smallcaps{color:#9aadd1!important}
section[data-testid="stSidebar"] [role="radiogroup"]{gap:7px!important}
section[data-testid="stSidebar"] [role="radiogroup"] label{background:#1d2c4b!important;border:1px solid #2d3c5b!important;border-radius:12px!important;padding:10px 11px!important;margin:0!important;min-height:47px!important;display:flex!important;align-items:center!important}
section[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked){background:#5046c5!important;border-color:#887eff!important;box-shadow:inset 3px 0 #b8afff!important}
section[data-testid="stSidebar"] [role="radiogroup"] label p{font-size:13px!important;font-weight:750!important;color:#fff!important;white-space:normal!important}
section[data-testid="stSidebar"] [role="radiogroup"] label [data-testid="stMarkdownContainer"]{background:transparent!important}
section[data-testid="stSidebar"] hr{border-color:#354461!important}
section[data-testid="stSidebar"] [data-testid="stSlider"] *{color:#d9e3fa!important}
section[data-testid="stSidebar"] [data-testid="stThumbValue"]{color:#fff!important}
section[data-testid="stSidebar"] .stMarkdown p{line-height:1.6}
h1,h2,h3{font-family:'Space Grotesk',sans-serif!important;letter-spacing:-.035em!important;color:var(--ink)}
h1{font-size:2.5rem!important;line-height:1.14!important}h3{font-size:1.12rem!important}
[data-testid="stMain"] [data-testid="stVerticalBlockBorderWrapper"]:has(>div[data-testid="stVerticalBlock"]){border-color:var(--line)!important;border-radius:18px!important}
[data-testid="stMain"] [data-testid="stMetric"]{background:#fff!important;border:1px solid var(--line)!important;border-radius:16px!important;padding:17px 19px!important;box-shadow:0 5px 20px rgba(23,36,62,.035)!important}
[data-testid="stMain"] [data-testid="stMetricLabel"] *{color:#697892!important;font-weight:750!important;font-size:12px!important}
[data-testid="stMain"] [data-testid="stMetricValue"] *{color:#16243f!important;font-family:'Space Grotesk',sans-serif!important}
[data-testid="stMain"] [data-testid="stMetricDelta"] *{font-weight:700!important}
[data-testid="stMain"] [data-testid="stWidgetLabel"] p{color:#33415d!important;font-weight:700!important}
[data-testid="stMain"] [data-baseweb="select"]>div,[data-testid="stMain"] [data-baseweb="input"]>div,[data-testid="stMain"] textarea{background:#fff!important;color:#16243f!important;border-color:#d7deeb!important}
[data-testid="stMain"] [data-baseweb="select"] *,[data-testid="stMain"] [data-baseweb="input"] input,[data-testid="stMain"] textarea{color:#16243f!important}
[role="listbox"] *,[role="option"] *{color:#16243f!important}
[data-testid="stMain"] [data-testid="stAlert"] *{color:#223352!important}
.stButton>button,.stDownloadButton>button{border-radius:11px!important;font-weight:750!important;min-height:42px!important}
.stButton>button[kind="primary"],.stDownloadButton>button[kind="primary"]{background:#6557ed!important;color:white!important;border:0!important}
.smallcaps{font-size:11px;font-weight:800;letter-spacing:.14em;color:#7b88a2;text-transform:uppercase}
.hero{background:linear-gradient(115deg,#142440 0%,#262b64 64%,#5140a7 100%);border-radius:21px;padding:33px 36px;margin-bottom:22px;position:relative;overflow:hidden;box-shadow:0 12px 30px rgba(33,36,87,.12)}
.hero:after{content:'◈';position:absolute;right:5%;top:-75px;font-size:230px;color:#ffffff0a;pointer-events:none}
.hero .eyebrow{color:#aebdfb!important;font-size:11px;font-weight:800;letter-spacing:.2em}
.hero h1{color:#fff!important;margin:12px 0!important;font-size:2.5rem!important}
.hero p{color:#dce3fb!important;font-size:15px;max-width:740px;margin-bottom:0}
.section-head{display:flex;align-items:center;justify-content:space-between;margin:28px 0 12px}
.section-head h3{margin:0!important}
.pill{display:inline-block;background:#eae8ff;color:#594dd2;border-radius:100px;padding:6px 12px;font-size:11px;font-weight:800;letter-spacing:.03em}
.note{background:#ecf0f9;border-left:3px solid #6d5ef8;padding:14px 17px;border-radius:0 10px 10px 0;color:#42516b;font-size:13px}
.brand{font-family:'Space Grotesk',sans-serif;font-weight:800}
</style>""", unsafe_allow_html=True)

NAV = ["◈  Overview", "▥  Experiment Builder", "⌁  Statistical Analysis", "◷  Experiment History", "⇩  Data & Export"]
with st.sidebar:
    st.markdown('<div class="brand">SIGNAL<span>.</span></div><div class="brand-sub">EXPERIMENTATION STUDIO / 017</div>', unsafe_allow_html=True)
    page = st.radio("WORKSPACE", NAV, label_visibility="collapsed")
    st.divider()
    st.markdown('<div class="smallcaps" style="color:#9CAED4">LAB SETTINGS</div>', unsafe_allow_html=True)
    alpha = st.select_slider("Significance threshold", options=[0.01,0.05,0.10], value=0.05, format_func=lambda x: f"{int(x*100)}% alpha")
    st.caption("Two-sided pooled-proportion z-test. Educational analysis; not a causal guarantee.")
    st.divider()
    st.caption("DAY 17 / 60  •  PYTHON + STATISTICS")

@st.cache_data(show_spinner=False)
def generate_experiment(n_a:int,n_b:int,rate_a:float,rate_b:float,seed:int):
    rng=np.random.default_rng(seed)
    days=pd.date_range(end=pd.Timestamp.today().normalize(),periods=28)
    counts_a=rng.multinomial(n_a,[1/28]*28)
    counts_b=rng.multinomial(n_b,[1/28]*28)
    wins_a=rng.binomial(counts_a,rate_a)
    wins_b=rng.binomial(counts_b,rate_b)
    return pd.DataFrame({"date":list(days)*2,"variant":["Control"]*28+["Treatment"]*28,"visitors":list(counts_a)+list(counts_b),"conversions":list(wins_a)+list(wins_b)})

def analyse(df):
    totals=df.groupby('variant')[['visitors','conversions']].sum()
    a=totals.loc['Control'];b=totals.loc['Treatment']
    na,nb=int(a.visitors),int(b.visitors);xa,xb=int(a.conversions),int(b.conversions)
    if min(na,nb)<1 or xa>na or xb>nb or min(xa,xb)<0: raise ValueError('Each variant needs valid visitors and conversions.')
    pa=xa/na;pb=xb/nb;diff=pb-pa
    pooled=(xa+xb)/(na+nb)
    se=math.sqrt(pooled*(1-pooled)*(1/na+1/nb))
    z=diff/se if se>0 else 0.0
    p=math.erfc(abs(z)/math.sqrt(2)) if se>0 else 1.0
    unpooled=math.sqrt(pa*(1-pa)/na+pb*(1-pb)/nb)
    # Approximate normal critical values for the available alpha choices.
    critical={0.01:2.575829,0.05:1.959964,0.10:1.644854}[alpha]
    lo=diff-critical*unpooled;hi=diff+critical*unpooled
    return dict(na=na,nb=nb,xa=xa,xb=xb,pa=pa,pb=pb,diff=diff,lift=(diff/pa*100 if pa else None),z=z,p=p,lo=lo,hi=hi,significant=p<alpha)

def figure_base(fig,height=330):
    fig.update_layout(height=height,margin=dict(l=15,r=15,t=30,b=12),paper_bgcolor='rgba(0,0,0,0)',plot_bgcolor='rgba(0,0,0,0)',font=dict(family='DM Sans',color='#52617D'),legend=dict(orientation='h',y=1.16,x=0),hovermode='x unified')
    fig.update_xaxes(showgrid=False,zeroline=False)
    fig.update_yaxes(gridcolor='#E9EDF5',zeroline=False)
    return fig

def section(name,tag=''):
    st.markdown(f'<div class="section-head"><h3>{name}</h3><span class="pill">{tag}</span></div>',unsafe_allow_html=True)

def header(title,description,tag):
    st.markdown(f'<div class="hero"><div class="eyebrow">{tag}</div><h1>{title}</h1><p>{description}</p></div>',unsafe_allow_html=True)

if 'n_a' not in st.session_state:
    st.session_state.update(n_a=5400,n_b=5400,rate_a=0.115,rate_b=0.136,seed=17)

if page == NAV[1]:
    header('Experiment Builder','Configure an experiment, simulate randomized outcomes, and inspect the resulting data.','02 / CONFIGURE & SIMULATE')
    with st.container(border=True):
        section('Experiment parameters','EDITABLE')
        c1,c2=st.columns(2,gap='large')
        with c1:
            n_a=st.number_input('Control visitors',min_value=100,max_value=200000,step=100,key='n_a')
            rate_a=st.slider('Control conversion probability',0.01,0.50,key='rate_a',format='%.3f')
        with c2:
            n_b=st.number_input('Treatment visitors',min_value=100,max_value=200000,step=100,key='n_b')
            rate_b=st.slider('Treatment conversion probability',0.01,0.50,key='rate_b',format='%.3f')
        seed=st.number_input('Reproducible random seed',min_value=0,max_value=100000,key='seed')
        st.caption('Changes update the simulated experiment immediately. The inputs are probabilities, not guaranteed observed rates.')

if 'uploaded_df' not in st.session_state:
    st.session_state.uploaded_df=None

df=st.session_state.uploaded_df if st.session_state.uploaded_df is not None else generate_experiment(st.session_state.n_a,st.session_state.n_b,st.session_state.rate_a,st.session_state.rate_b,st.session_state.seed)
try:
    result=analyse(df)
except (ValueError,KeyError) as exc:
    st.error(f'Unable to analyse the dataset: {exc}')
    st.stop()
r=result

if page == NAV[0]:
    header('Make decisions with evidence.','An interactive command centre for A/B testing, conversion analysis, and transparent statistical inference.','01 / EXPERIMENT COMMAND CENTRE')
    st.markdown('<div class="smallcaps">LIVE EXPERIMENT SNAPSHOT · SYNTHETIC DEMO OR UPLOADED DATA</div>',unsafe_allow_html=True)
    c1,c2,c3,c4=st.columns(4)
    c1.metric('CONTROL CONVERSION',f'{r["pa"]:.2%}',f'{r["xa"]:,} conversions',delta_color='off')
    c2.metric('TREATMENT CONVERSION',f'{r["pb"]:.2%}',f'{r["xb"]:,} conversions',delta_color='off')
    c3.metric('RELATIVE LIFT',f'{r["lift"]:+.2f}%' if r['lift'] is not None else 'N/A',f'{r["diff"]*100:+.2f} pp')
    c4.metric('P-VALUE',f'{r["p"]:.4f}','Significant' if r['significant'] else 'Inconclusive',delta_color='off')
    section('Experiment performance','28-DAY VIEW')
    left,right=st.columns([1.55,1],gap='large')
    with left:
        with st.container(border=True):
            day=df.pivot_table(index='date',columns='variant',values=['visitors','conversions'],aggfunc='sum',fill_value=0).sort_index()
            fig=go.Figure()
            for variant,color in [('Control','#6D5EF8'),('Treatment','#13B7A6')]:
                conv=day[('conversions',variant)].cumsum()
                visits=day[('visitors',variant)].cumsum()
                fig.add_trace(go.Scatter(x=day.index,y=conv/visits*100,mode='lines',name=variant,line=dict(color=color,width=3),hovertemplate='%{y:.2f}%<extra></extra>'))
            fig.update_yaxes(ticksuffix='%')
            st.plotly_chart(figure_base(fig),use_container_width=True)
    with right:
        with st.container(border=True):
            fig=go.Figure(go.Bar(x=['Control','Treatment'],y=[r['pa']*100,r['pb']*100],marker_color=['#6D5EF8','#13B7A6'],text=[f'{r["pa"]:.2%}',f'{r["pb"]:.2%}'],textposition='outside',width=.48))
            fig.update_yaxes(ticksuffix='%',range=[0,max(r['pa'],r['pb'])*130 if max(r['pa'],r['pb']) else 1])
            st.plotly_chart(figure_base(fig),use_container_width=True)
    section('Decision brief','STATISTICAL READOUT')
    if r['significant']:
        st.success(f'Observed difference is statistically significant at α={alpha:.0%}. Treatment is {"higher" if r["diff"]>0 else "lower"} than control in this sample (p={r["p"]:.4g}).')
    else:
        st.info(f'Inconclusive at α={alpha:.0%}: the data do not establish a difference (p={r["p"]:.4g}). Avoid declaring a winner.')
    st.markdown('<div class="note">Statistical significance is not the same as practical impact. This demonstration assumes independent, randomized observations; repeated peeking and multiple tests require additional safeguards.</div>',unsafe_allow_html=True)

elif page == NAV[1]:
    section('Observed outcomes','SIMULATED')
    c1,c2,c3=st.columns(3)
    c1.metric('Total visitors',f'{r["na"]+r["nb"]:,}')
    c2.metric('Total conversions',f'{r["xa"]+r["xb"]:,}')
    c3.metric('Observed treatment lift',f'{r["lift"]:+.2f}%' if r['lift'] is not None else 'N/A')
    with st.container(border=True):
        st.dataframe(df.head(14),use_container_width=True,hide_index=True)
    st.caption('The simulation uses independent binomial draws per day. Real experiments require proper randomization and instrumentation.')

elif page == NAV[2]:
    header('Statistical Analysis','Go beyond the headline conversion rate. Examine uncertainty, test statistics, and the assumptions behind the result.','03 / INFERENCE ENGINE')
    c1,c2,c3,c4=st.columns(4)
    c1.metric('Z statistic',f'{r["z"]:+.3f}')
    c2.metric('Two-sided p-value',f'{r["p"]:.5f}')
    c3.metric('Absolute difference',f'{r["diff"]*100:+.2f} pp')
    c4.metric('Confidence level',f'{(1-alpha)*100:.0f}%')
    section('Confidence interval for treatment − control','NORMAL APPROXIMATION')
    with st.container(border=True):
        fig=go.Figure()
        fig.add_shape(type='line',x0=0,x1=0,y0=-.5,y1=.5,line=dict(color='#E27B75',dash='dash',width=2))
        fig.add_trace(go.Scatter(x=[r['lo']*100,r['hi']*100],y=[0,0],mode='lines+markers',line=dict(color='#6D5EF8',width=8),marker=dict(size=13),name='Confidence interval'))
        fig.add_trace(go.Scatter(x=[r['diff']*100],y=[0],mode='markers',marker=dict(size=19,color='#13B7A6',symbol='diamond'),name='Observed difference'))
        fig.update_yaxes(visible=False,range=[-.6,.6]);fig.update_xaxes(title='Percentage-point difference (Treatment − Control)')
        st.plotly_chart(figure_base(fig,280),use_container_width=True)
        st.write(f'Estimated difference: **{r["diff"]*100:+.3f} percentage points**. Approximate {(1-alpha)*100:.0f}% confidence interval: **[{r["lo"]*100:+.3f}, {r["hi"]*100:+.3f}] pp**.')
    section('Methodology & assumptions','TRANSPARENT')
    st.markdown('''**Method:** Two-sided pooled two-proportion z-test. **Interval:** Unpooled normal (Wald) interval for the difference in conversion probabilities. Both are large-sample approximations.

**Interpretation:** A small p-value indicates incompatibility with the null hypothesis of equal conversion probabilities under the test assumptions; it does **not** mean the probability the null hypothesis is true is small.

**Caveats:** Random assignment, independent observations, sufficient expected successes/failures, a predefined stopping rule, and an appropriate metric definition are important. For small samples or extreme rates, exact or score-based methods are preferable.''')
    if min(r['xa'],r['xb'],r['na']-r['xa'],r['nb']-r['xb'])<5:
        st.warning('Low event counts detected. Normal approximation may be unreliable; use an exact or score-based method.')

elif page == NAV[3]:
    header('Experiment History','Explore a reproducible demonstration of historical product experiments. These records are synthetic, not saved production runs.','04 / EXPERIMENT ARCHIVE')
    rows=[]
    for i,(title,ra,rb,na,nb) in enumerate([
        ('Onboarding headline',.095,.112,4200,4200),('CTA button copy',.141,.146,5600,5600),('Signup form layout',.082,.107,4800,4800),('Landing page hero',.124,.118,3900,3900),('Search result layout',.176,.192,6200,6200),('Notification prompt',.063,.069,7100,7100),
    ]):
        d=generate_experiment(na,nb,ra,rb,100+i)
        s=analyse(d)
        rows.append({'Experiment':title,'Control':f'{s["pa"]:.2%}','Treatment':f'{s["pb"]:.2%}','Lift':f'{s["lift"]:+.1f}%' if s['lift'] is not None else 'N/A','P-value':round(s['p'],4),'Result':'Significant' if s['significant'] else 'Inconclusive','Visitors':na+nb})
    history=pd.DataFrame(rows)
    st.dataframe(history,use_container_width=True,hide_index=True)
    st.download_button('Download synthetic experiment archive',history.to_csv(index=False).encode(),file_name='signal_experiment_history.csv',mime='text/csv',type='primary')
    st.caption('This archive is generated deterministically for demonstration. It is not a persistent database of experiments.')

else:
    header('Data & Export','Bring your own daily experiment aggregates or export a reproducible analysis report.','05 / DATA OPERATIONS')
    with st.container(border=True):
        st.markdown('### Upload experiment data')
        st.write('Upload a CSV with **date, variant, visitors, conversions**. Variant names must be **Control** and **Treatment**.')
        uploaded=st.file_uploader('Experiment CSV',type=['csv'])
        if uploaded is not None:
            try:
                incoming=pd.read_csv(uploaded)
                needed={'date','variant','visitors','conversions'}
                if not needed.issubset(incoming.columns):raise ValueError(f'Missing columns: {sorted(needed-set(incoming.columns))}')
                incoming=incoming[['date','variant','visitors','conversions']].copy()
                incoming['date']=pd.to_datetime(incoming['date'],errors='raise')
                for field in ('visitors','conversions'):
                    incoming[field]=pd.to_numeric(incoming[field],errors='raise')
                    if not np.isfinite(incoming[field]).all() or (incoming[field]<0).any() or (incoming[field]%1!=0).any():raise ValueError(f'{field} must contain nonnegative integers')
                    incoming[field]=incoming[field].astype(int)
                if (incoming['conversions']>incoming['visitors']).any():raise ValueError('Conversions cannot exceed visitors')
                if set(incoming['variant'])!={'Control','Treatment'}:raise ValueError('CSV must contain exactly Control and Treatment variants')
                if len(incoming)>50000:raise ValueError('Maximum 50,000 rows')
                st.session_state.uploaded_df=incoming
                st.success('CSV validated. Uploaded data now powers all analysis pages.')
            except (ValueError,TypeError,pd.errors.ParserError) as exc:st.error(f'Invalid CSV: {exc}')
        if st.session_state.uploaded_df is not None:
            if st.button('Return to synthetic demo'):
                st.session_state.uploaded_df=None
                st.rerun()
    section('Export current experiment','CSV + TEXT')
    a,b=st.columns(2)
    a.download_button('↓ Download daily data',df.to_csv(index=False).encode(),file_name='signal_daily_experiment.csv',mime='text/csv',use_container_width=True,type='primary')
    report=f'''SIGNAL — EXPERIMENT REPORT\nGenerated: {datetime.now():%Y-%m-%d %H:%M}\nSource: {'Uploaded CSV' if st.session_state.uploaded_df is not None else 'Synthetic demonstration'}\nAlpha: {alpha}\nControl: {r['xa']}/{r['na']} ({r['pa']:.4%})\nTreatment: {r['xb']}/{r['nb']} ({r['pb']:.4%})\nAbsolute difference: {r['diff']*100:+.4f} percentage points\nRelative lift: {f"{r['lift']:+.3f}%" if r['lift'] is not None else 'N/A'}\nTwo-sided pooled z: {r['z']:.5f}\nP-value: {r['p']:.6g}\nApproximate {(1-alpha)*100:.0f}% CI: [{r['lo']*100:+.4f}, {r['hi']*100:+.4f}] pp\nConclusion: {'Statistically significant' if r['significant'] else 'Inconclusive'}\nDisclaimer: Educational analysis. Assumes independent randomized observations, no peeking or multiple testing.\n'''
    b.download_button('↓ Download analysis report',report.encode(),file_name='signal_experiment_report.txt',mime='text/plain',use_container_width=True)
    with st.expander('Preview current data'):
        st.dataframe(df.head(100),use_container_width=True,hide_index=True)

st.markdown('<div style="margin-top:36px;padding-top:16px;border-top:1px solid #E1E5EF;color:#8994AA;font-size:12px">SIGNAL / DAY 17 · 60-DAY PROJECT MARATHON · Built with Python, Streamlit, NumPy & Plotly · Educational statistical analysis</div>',unsafe_allow_html=True)
