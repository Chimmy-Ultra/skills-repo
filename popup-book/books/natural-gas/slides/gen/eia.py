import pandas as pd
D='/home/claude/natgas-deck/data/'
def load(s):
    x=pd.read_excel(D+s+'.xls',sheet_name='Data 1',header=2); x.columns=['date','v']; x['date']=pd.to_datetime(x['date']); return x.dropna().set_index('date')['v']
def bcfd(s):  # monthly MMcf -> Bcf/d
    m=load(s); return m/ m.index.days_in_month /1000
