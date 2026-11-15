"""Scrambled Sobol test of the three-particle product of exact pair weights.

Run with uv run --with numpy --with scipy --with mpmath --with sympy
    --with python-flint python <this-file>.
The exact product-Bergman metric is used as a control variate.
"""

from pathlib import Path
import argparse
import json
import sys

import mpmath as mp
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.stats import qmc
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "kernel"))
from bergman import layer_data


def exact_metric(h, powers):
    upper, c, f, b, z, exponents, polynomials = layer_data(h, 3)
    delta = sp.prod(z[i]-z[j] for i in range(3) for j in range(i+1, 3))
    u = sum((z[i]-z[j])**2 for i in range(3) for j in range(i+1, 3))
    v = sp.prod(sum(z)-3*z[i] for i in range(3))
    target = [sp.Poly(delta**2*u**i*v**j, *z) for i,j in powers]
    coeff = sp.Matrix([[t.coeff_monomial(e) for t in target] for e in exponents])
    change = f.T.gauss_jordan_solve(coeff)[0]
    return -change.T*c*change, change.T*b*change


def build_weight():
    cache = HERE / "weight-table.npz"
    mp.mp.dps = 40
    a = mp.mpf(225)/242
    s = mp.sqrt(mp.mpf(104)/11)
    roots = [mp.mpf(12), -2+s, -2-s]
    bs = [4*a/mp.fprod(l-r for r in roots if r != l) for l in roots]
    nus = [-mp.mpf(1)/2+mp.sqrt(l+mp.mpf(1)/4) for l in roots]

    def exact(x):
        return float(mp.re(sum(b*mp.legenp(nu, 0, 1+2*x) for b,nu in zip(bs,nus))/x**2))

    if cache.exists():
        data = np.load(cache)
        ts, values = data["t"], data["value"]
    else:
        ts = np.linspace(-14, 16, 1501)
        values = np.array([exact(mp.exp(float(t))) for t in ts])
        np.savez(cache, t=ts, value=values)
    spline = CubicSpline(ts, np.log(values))
    b0 = float(bs[0])

    def weight(x):
        t = np.log(np.maximum(x, 1.e-300))
        output = np.exp(spline(np.clip(t, ts[0], ts[-1])))
        output = np.where(t < ts[0], float(a), output)
        output = np.where(t > ts[-1], b0*(20*x+30+12/x+1/x**2), output)
        return output

    probes = np.linspace(-13.99,15.99,41)
    errors = [abs(weight(np.exp(t))/exact(mp.exp(float(t)))-1) for t in probes]
    print(json.dumps({"weight_interpolation_max_relative_error_at_41_probes":max(errors)}),flush=True)
    return weight


def run(log2, replicates, seed, epsilon=0.0, linear=0.0):
    metrics = [exact_metric(12,[(0,0)]), exact_metric(14,[(1,0)]), exact_metric(18,[(3,0),(0,2)])]
    exact_m = np.array([float(metrics[0][0][0,0]),float(metrics[1][0][0,0]),
                        float(metrics[2][0][0,0]),float(metrics[2][0][0,1]),float(metrics[2][0][1,1])])
    exact_b = np.array([float(metrics[0][1][0,0]),float(metrics[1][1][0,0]),
                        float(metrics[2][1][0,0]),float(metrics[2][1][0,1]),float(metrics[2][1][1,1])])
    print(json.dumps({"exact_M":[str(x) for x in exact_m],"exact_B":[str(x) for x in exact_b]}),flush=True)
    k = build_weight()
    a3 = (225/242)**3
    estimates = []
    raw_estimates = []
    derivatives = []
    fitted_coefficients = []
    fitted_estimates = []
    for r in range(replicates):
        point = qmc.Sobol(5,scramble=True,seed=seed+r).random_base2(log2)
        radius = np.sqrt(1-(1-point[:,:3])**(1/3))
        z = radius.astype(complex)
        z[:,1:] *= np.exp(2j*np.pi*point[:,3:])
        diff = [z[:,i]-z[:,j] for i in range(3) for j in range(i+1,3)]
        dnorm = np.prod(np.stack([np.abs(t)**4 for t in diff]),axis=0)
        uu = sum(t*t for t in diff)
        vv = np.prod(z.sum(axis=1)[:,None]-3*z,axis=1)
        fs = np.stack([np.ones(len(z)),np.abs(uu)**2,np.abs(uu)**6,
                       np.real(uu**3*np.conjugate(vv**2)),np.abs(vv)**4],axis=1)
        fs *= dnorm[:,None]
        w = np.ones(len(z))
        connected = np.ones(len(z))
        for i in range(3):
            for j in range(i+1,3):
                xx = ((1-radius[:,i]**2)*(1-radius[:,j]**2)/np.abs(z[:,i]-z[:,j])**2)
                w *= k(xx)
                connected *= xx/(1+xx)
        base_estimate = a3*exact_b + ((w-a3)[:,None]*fs).mean(axis=0)/27
        connected_moment = (w[:,None]*connected[:,None]*fs).mean(axis=0)/27
        ratio = exact_m[1]/exact_m[0]
        fit = (ratio*base_estimate[0]-base_estimate[1])/(connected_moment[1]-ratio*connected_moment[0])
        fitted = base_estimate+fit*connected_moment
        fitted_coefficients.append(fit)
        fitted_estimates.append(fitted*exact_m[0]/fitted[0])
        w *= np.exp(epsilon*connected)*(1+linear*connected)
        estimate = a3*exact_b + ((w-a3)[:,None]*fs).mean(axis=0)/27
        estimates.append(estimate)
        raw_estimates.append(fs.mean(axis=0)/27)
        log_derivative = (w[:,None]*connected[:,None]*fs).mean(axis=0)/(27*estimate)
        derivatives.append(log_derivative-log_derivative[0])
        normalized = estimate * exact_m[0]/estimate[0]
        print(json.dumps({"replicate":r,"M_pair":estimate.tolist(),
                          "normalized_relative_error":(normalized/exact_m-1).tolist()}),flush=True)
    estimates = np.array(estimates)
    normalized = estimates*(exact_m[0]/estimates[:,0])[:,None]
    mean = normalized.mean(axis=0)
    stderr = normalized.std(axis=0,ddof=1)/np.sqrt(replicates)
    fitted_estimates = np.array(fitted_estimates)
    result = {"log2_samples":log2,"replicate_count":replicates,"seed":seed,"epsilon":epsilon,"linear":linear,
              "exact_M":exact_m.tolist(),"exact_B":exact_b.tolist(),
              "pair_mean":estimates.mean(axis=0).tolist(),
              "normalization":float(exact_m[0]/estimates.mean(axis=0)[0]),
              "normalized_mean":mean.tolist(),"normalized_standard_error":stderr.tolist(),
              "relative_error":(mean/exact_m-1).tolist(),
              "relative_standard_error":(stderr/np.abs(exact_m)).tolist(),
              "normalized_log_derivative":np.mean(derivatives,axis=0).tolist(),
              "fitted_linear_coefficient":float(np.mean(fitted_coefficients)),
              "fitted_linear_coefficient_standard_error":float(np.std(fitted_coefficients,ddof=1)/np.sqrt(replicates)),
              "fitted_relative_error":(fitted_estimates.mean(axis=0)/exact_m-1).tolist(),
              "fitted_relative_standard_error":(fitted_estimates.std(axis=0,ddof=1)/(np.sqrt(replicates)*np.abs(exact_m))).tolist(),
              "raw_bergman_mean":np.mean(raw_estimates,axis=0).tolist()}
    print(json.dumps(result),flush=True)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--log2",type=int,default=18)
    parser.add_argument("--replicates",type=int,default=8)
    parser.add_argument("--seed",type=int,default=20261115)
    parser.add_argument("--output",type=Path)
    parser.add_argument("--epsilon",type=float,default=0.0)
    parser.add_argument("--linear",type=float,default=0.0)
    args=parser.parse_args()
    result=run(args.log2,args.replicates,args.seed,args.epsilon,args.linear)
    if args.output:
        args.output.write_text(json.dumps(result,indent=2)+"\n")
