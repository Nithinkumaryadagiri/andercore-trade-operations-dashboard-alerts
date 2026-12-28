def kpis(trades):
    if not trades: return {"trades":0,"on_time_pct":0,"avg_margin_pct":0,"delayed":0}
    delayed=sum(t["delay_days"]>0 for t in trades)
    return {"trades":len(trades),"on_time_pct":round(100*(len(trades)-delayed)/len(trades),1),
            "avg_margin_pct":round(sum(t["margin_pct"] for t in trades)/len(trades),2),"delayed":delayed}
def alerts(trades):
    out=[]
    for t in trades:
        if t["delay_days"]>=5: out.append({"id":t["id"],"reason":"severe_delay","owner":"logistics"})
        if t["margin_pct"]<5: out.append({"id":t["id"],"reason":"low_margin","owner":"sales"})
    return out
def time_saved(manual_minutes,automated_minutes,runs):
    return max(0,(manual_minutes-automated_minutes)*runs)
if __name__=="__main__":
    t=[{"id":"T1","delay_days":6,"margin_pct":3},{"id":"T2","delay_days":0,"margin_pct":14}]
    print(kpis(t),alerts(t),time_saved(45,5,20))
