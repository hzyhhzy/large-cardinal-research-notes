"""One bounded check of the graded version."""
from example_rise import example
from surge import rules


if __name__ == "__main__":
    A,r,h,v = example()
    g = [x if x==h else 0 for x in range(len(r))]
    f = lambda w,p,q,x:v.get((w,p,q,x),len(r))
    assert all(rules(1,A,r,g,f))
    g[h]=0
    assert not all(rules(1,A,r,g,f))
    print("17 positions accepted, erased grade rejected.")
