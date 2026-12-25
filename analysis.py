def pv(m,g,r,t):
    if r<=t: raise ValueError("Discount must exceed terminal growth")
    cf=[100*m*(1+g)**i for i in range(1,6)]
    return sum(v/(1+r)**i for i,v in enumerate(cf,1))+cf[-1]*(1+t)/(r-t)/(1+r)**5
for args in [(.12,.08,.14,.02),(.17,.12,.12,.025),(.20,.18,.10,.03)]:
    print(round(pv(*args),1))
