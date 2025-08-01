import numpy as np, scipy.stats as si, math
def bs_price(cp, S, K, T, r, sigma):
    d1 = (np.log(S/K) + (r + 0.5*sigma**2)*T)/(sigma*np.sqrt(T))
    d2 = d1 - sigma*np.sqrt(T)
    return cp*S*si.norm.cdf(cp*d1) - cp*K*math.exp(-r*T)*si.norm.cdf(cp*d2)

# Exemple : Call européen
if __name__ == "__main__":
    print(bs_price(1, 100, 100, 1, 0.02, 0.20))
