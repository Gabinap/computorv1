from .basics_op import ft_abs, ft_sqrt, ft_pow, ft_cbrt
from .poly import EPS, Poly, degree, format_number as f_n

PI = 3.141592653589793


def solve_deg1(a: float, b: float) -> float:
    return (-b) / a


def solve_deg2(a: float, b: float, c: float) \
        -> tuple[float, float, float | None]:
    x = ft_pow(b, 2) - 4*a*c
    if ft_abs(x) <= EPS:
        return (x, -b/(2*a), x)
    if x > 0:
        s1 = (-b + ft_sqrt(x)) / (2*a)
        s2 = (-b - ft_sqrt(x)) / (2*a)
        return (x, s1, s2)
    else:
        real = -b/(2*a)
        unreal = ft_sqrt(-x)/ft_abs(2*a)
        return (x, real, unreal)


def solve_deg3(a: float, b: float, c: float, d: float) \
        -> tuple[int, float, float | None, float | None]:
    # p = (3ac - b²) / (3a²)
    p = (3*a*c - ft_pow(b, 2)) / (3*ft_pow(a, 2))

    # q = (2b³ - 9abc + 27a²d) / (27a³)
    q = (2*ft_pow(b, 3) - 9*a*b*c + 27*ft_pow(a, 2)*d) / (27*ft_pow(a, 3))

    # discriminant = Δ = -(4p³ + 27q²)
    delta = -(4*ft_pow(p, 3) + 27*ft_pow(q, 2))

    def root_formula(t: float) -> float:
        return t - b/(3*a)

    # one or two roots
    if ft_abs(delta) <= EPS:
        if ft_abs(q) <= 0 and ft_abs(p) <= 0:
            t = 0
            return (0, root_formula(t), 0.0, 0.0)
        t1 = 3*q/p
        t2 = -3*q/(2*p)
        return (1, root_formula(t1), root_formula(t2), 0.0)

    # one real and two complex conjugate roots
    elif delta < 0:
        # t = ∛(-q/2 + √(q²/4 + p³/27)) + ∛(-q/2 - √(q²/4 + p³/27))
        t = ft_cbrt(-q/2 + ft_sqrt(ft_pow(q, 2)/4 + ft_pow(p, 3)/27)) \
            + ft_cbrt(-q/2 - ft_sqrt(ft_pow(q, 2)/4 + ft_pow(p, 3)/27))
        # D = q²/4 + p³/27
        D = ft_pow(q, 2)/4 + ft_pow(p, 3)/27
        # u = ∛(-q/2 + √D)
        u = ft_cbrt(-q/2 + ft_sqrt(D))
        # v = ∛(-q/2 - √D)
        v = ft_cbrt(-q/2 - ft_sqrt(D))
        #       ω = -1/2 + i·√3/2
        #       w = (-1/2, ft_sqrt(3)/2)
        t1 = u + v
        t_real_part = -(u+v)/2
        t_imag_part = (ft_sqrt(3)/2) * (u - v)

        return (2, root_formula(t1),
                root_formula(t_real_part), root_formula(t_imag_part))

    # 3 reals roots
    elif delta > 0:
        # t_k = 2√(-p/3) · cos( (1/3)·acos( (3q/(2p))·√(-3/p) ) - 2πk/3 )
        kk = [0, 1, 2]
        primitive_for_t = lambda t: ft_cbrt(t) + p*t + q
        return (3, root_formula(t_k(kk[0])), root_formula(t_k(kk[1])), root_formula(t_k(kk[2])))


SOLVERS = {1: solve_deg1, 2: solve_deg2, 3: solve_deg3}


def solve(poly: Poly) -> None:
    d = degree(poly)
    if d == 0:
        c = poly.get(0, 0)
        if ft_abs(c) < EPS:
            print("Any real number is a solution.")
        else:
            print("No solution.")
    elif d not in SOLVERS:
        print(
            "The polynomial degree is strictly greater than 3, I can't solve.")
    else:
        print(f"Polynomial degree: {d}")
        coeffs = [poly.get(k, 0) for k in range(d, -1, -1)]
        solved = SOLVERS[d](*coeffs)

        def f_nt(n: float) -> str:
            return f_n(n, True)
        if d in (0, 1):
            print("The solution is:")
            print(f_nt(solved))
        elif d == 2:
            x, r, ur = solved
            if ft_abs(x) <= EPS:
                print("The solution is:")
                print(f_nt(r))
            elif x < 0:
                print("Discriminant is strictly negative, "
                      "the two solutions are:")
                print(f"{f_nt(r)} + i{f_nt(ur)}")
                print(f"{f_nt(r)} - i{f_nt(ur)}")
            else:
                print("Discriminant is strictly positive, "
                      "the two solutions are:")
                print(f_nt(r))
                print(f_nt(ur))
        elif d == 3:
            x, t1, t2, t3 = solved
            if x == 0:
                print(
                    "Discriminant is nil (q and p as well), the solution is:")
                print(t1)
            elif x == 1:
                print(
                    "Discriminant is nul (q or p isn't), the two solution are:"
                    )
                print("\n".join(f_nt(t1), f_nt(t2)))
            elif x == 2:
                f_complex: str = f_nt(t2) + " + i" + f_nt(t3)
                s_complex: str = f_nt(t2) + " - i" + f_nt(t3)
                print("Discriminant is strictly negative, "
                      "the real solution and two complex roots are: ")
                print("\n".join(f_nt(t1), f_nt(f_complex), f_nt(s_complex)))
            elif x == 3:
                print("Discriminant is strictly positive, "
                      "the 3 reals solutions are:")
                print("\n".join(f_nt(t1), f_nt(t2), f_nt(t3)))
