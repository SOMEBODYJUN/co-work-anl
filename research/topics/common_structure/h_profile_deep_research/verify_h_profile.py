import math

# Example F(u,n)=n(a,b), S=R x {0}; a=b=1, lambda=1/4, alpha=3.
a = b = 1.0
lam = 0.25
alpha = 3.0
kappa = a*a/(a*a+b*b)
assert abs(kappa-0.5) < 1e-15

def q(tau):
    return (1+b*tau)**2/(a*a+b*b)
def H(tau):
    return q(tau)-tau*tau
m = 2*(b-a*a*lam)/(a*a+b*b)
assert abs(m-0.75) < 1e-15
A2 = 1-kappa
# Exact normal contraction for relaxed PPA
ratio = (1+(1-alpha)*lam*b)/(1+lam*b)
assert abs(ratio-0.4) < 1e-15
assert 0 < alpha < 2/(1-kappa)
# Check the profile inequality at n=1
lhs = q((1-alpha)*lam) + alpha*(2-alpha*A2)*lam*lam
rhs = q(lam) - alpha*lam*m
assert abs(lhs-rhs) < 1e-14

# Rotational monotone operator A=[[0,-1],[1,0]]
# q(tau)=1+tau^2, H(tau)=1, explicit forward expands by 1+gamma^2.
gamma=0.3
assert abs((1+gamma*gamma)-1.09) < 1e-15

# Singular metric M=diag(1,0): kernel changes are invisible.
# x-y=(0,1) has ||x-y||_M=0, so no M-distance certificate can see it.
M_kernel_displacement = (0.0, 1.0)
assert M_kernel_displacement[0] == 0.0

print({
    'kappa': kappa,
    'm': m,
    'relaxed_distance_ratio': ratio,
    'alpha_geometric_limit': 2/(1-kappa),
    'profile_inequality_gap': lhs-rhs,
    'rotation_forward_expansion': 1+gamma*gamma,
    'status': 'all_checks_passed',
})
