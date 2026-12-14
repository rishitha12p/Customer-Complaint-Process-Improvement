from pathlib import Path
import numpy as np
import pandas as pd

OUT=Path("outputs"); OUT.mkdir(exist_ok=True)
rng=np.random.default_rng(31); n=2200
opened=pd.to_datetime("2025-01-01")+pd.to_timedelta(rng.integers(0,365,n),unit="D")
priority=rng.choice(["Low","Medium","High","Critical"],n,p=[.25,.4,.25,.1])
category=rng.choice(["Billing","Delivery","Product quality","Account access","Refund"],n)
base={"Low":72,"Medium":48,"High":24,"Critical":8}
resolution=[max(1,rng.normal(base[p],base[p]*.35)) for p in priority]
df=pd.DataFrame({
 "complaint_id":[f"CC{i:05}" for i in range(n)],
 "opened_at":opened,"priority":priority,"category":category,
 "channel":rng.choice(["Email","Phone","Web","Chat"],n),
 "resolution_hours":np.round(resolution,1),
 "reopened":rng.binomial(1,.12,n)
})
df["sla_hours"]=df.priority.map({"Low":96,"Medium":72,"High":24,"Critical":8})
df["sla_breached"]=df.resolution_hours>df.sla_hours
df["resolution_month"]=df.opened_at.dt.to_period("M").astype(str)
df.to_csv(OUT/"complaints.csv",index=False)
kpis=df.groupby(["priority","category"],as_index=False).agg(
 complaints=("complaint_id","count"),
 avg_resolution_hours=("resolution_hours","mean"),
 sla_breach_rate=("sla_breached","mean"),
 reopen_rate=("reopened","mean")
)
kpis.to_csv(OUT/"complaint_sla_analysis.csv",index=False)
monthly=df.groupby("resolution_month",as_index=False).agg(
 complaints=("complaint_id","count"),
 sla_breach_rate=("sla_breached","mean"),
 avg_resolution_hours=("resolution_hours","mean")
)
monthly.to_csv(OUT/"monthly_complaint_kpis.csv",index=False)
print(kpis.sort_values("sla_breach_rate",ascending=False).head(8).to_string(index=False))
