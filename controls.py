"""Exact negative controls. Use the star of Ding--Song--Sun, Appendix A,
with different rational Boltzmann odds for a three-edge cancellation."""
from fractions import Fraction as Q
from itertools import product


def star(a,b):
    # Field odds a on the weaker leaf, 1/b on the stronger leaf.
    # Independent elimination of the two leaves at fixed root spin.
    odds = Q(3*a+1,3+a)*Q(4+b,4*b+1)
    var_root = 4*odds/(odds+1)**2
    expected = var_root*Q(5-1,5+1)
    z = x = y = xy = 0
    for u,v,w,t in product([-1,1],repeat=4):
        weight = (5**(u==v) * 3**(u==w) * 4**(u==t)
                  * a**(w==1) * b**(t==-1))
        z += weight
        x += u*weight
        y += v*weight
        xy += u*v*weight
    assert expected == Q(xy*z-x*y,z**2)
    return expected


weak = star(7,3)
strong = star(49,9)
zero = star(1,1)
assert weak < strong == zero
print('star covariance, mixed field x1, x2, zero:',weak,strong,zero)

# Mixture contrast: choose a common pin +/- uniformly on two otherwise
# independent spins with field odds 3 or 1/3. Conditional means +/- 1/2.
def second(t,l):
    return sum(Q((x+y)**2 * t**((x==l)+(y==l)),(1+t)**2)
               for x,y in product([-1,1],repeat=2))


mixed = (second(3,1)+second(3,-1))/2
free = second(1,1)
assert mixed == Q(5,2) > free == 2
print('symmetrized pin mixture vs free variance:',mixed,free)
