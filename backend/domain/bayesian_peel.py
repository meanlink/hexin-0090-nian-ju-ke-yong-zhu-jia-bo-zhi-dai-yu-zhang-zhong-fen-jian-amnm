import math

from sklearn.linear_model import BayesianRidge
from sklearn.preprocessing import StandardScaler


FEATURES=("length_mm","thickness_mm","drag","torn_ratio")


def vector(row):
    return [row[key] for key in FEATURES]


def estimate(rows,live,physical_ceiling):
    scaler=StandardScaler().fit([vector(row) for row in rows])
    model=BayesianRidge().fit(scaler.transform([vector(r) for r in rows]),[r["usable"] for r in rows])
    means,stdevs=model.predict(scaler.transform([vector(live)]),return_std=True)
    capacity=min(physical_ceiling,max(0,float(means[0])))
    sigma=float(stdevs[0])
    return capacity,sigma,max(0,math.floor(capacity-1.96*sigma))
