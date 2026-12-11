import importlib


from src import elliptic_curve_chabauty as s

importlib.reload(s)
from src.elliptic_curve_chabauty import EllipticCurveChabauty


### example 1 ###
t = polygen(QQ, 't')
K.<beta> = NumberField(t^4 - 5*t^2 + 5)
E = EllipticCurve([0, -5, 0, 5, 0])
E = E.change_ring(K)
x,y,z = E.ambient_space().gens()
phi = ((6*beta - 2*beta^3)*x + (3*beta^3 - 10*beta)*z)/5

ecc = EllipticCurveChabauty(E, phi)
ecc
ecc.solve()



### example 2 ###
t = polygen(QQ, 't')
K.<beta> = NumberField(t^4 - 5*t^2 + 5)
E = EllipticCurve([0, -5, 0, 5, 0])
E = E.change_ring(K)
x,y,z = E.ambient_space().gens()
phi = ((6*beta - 2*beta^3)*x + (3*beta^3 - 10*beta)*z)/5

ecc = EllipticCurveChabauty(E, phi)
ecc.solve()