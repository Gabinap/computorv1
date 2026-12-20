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
        if ft_abs(q) <= EPS and ft_abs(p) <= EPS:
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
                root_formula(t_real_part), t_imag_part)

    # 3 reals roots
    elif delta > 0:
        # On suppose Δ > 0 pour le cubique déprimé P(t) = t³ + pt + q,
        #  donc p < 0
        def P(t: float) -> float:
            return ft_pow(t, 3) + p*t + q
        # 1st step, critics points
        #  m = √(-p/3). La dérivée 3t² + p s'annule en -m et en +m
        m = ft_sqrt(-p/3)

        # 2nd step, Three intervals
        #  [-2m, -m], [-m, +m] et [+m, +2m].
        #  Sur chacun, P prend des signes opposés aux deux bouts,
        #  donc il contient exactement une racine.
        intervals: list[tuple[float, float]] = [(-2*m, -m), (-m, m), (m, 2*m)]

        # 3rd step, Pour chaque intervalle,
        # avec lo et hi ses extrémités, répète 62 fois
        #  a. mid = (lo + hi) / 2.
        #  b. Calcule P(mid).
        #  c. Si P(mid) a le même signe que P(lo), alors la racine est du côté
        #     de hi: lo = mid. Sinon elle est du côté de lo: hi = mid.
        res = []
        for lo, hi in intervals:
            for _ in range(62):
                mid = (lo + hi) / 2
                if (P(mid) > 0) == (P(lo) > 0):
                    # Pas de changement de signe entre lo et mid,
                    #  donc la racine est entre mid et hi.
                    lo = mid
                else:
                    hi = mid

            # 4th step, return to x.
            #  Quand l'intervalle est assez fin,
            #  prends son milieu, puis ajoute -b/(3a).
            res.append((lo + hi) / 2 + (-b/(3*a)))

        return (3, *res)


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
                print("Discriminant is zero (p and q as well), "
                      "the solution is:")
                print(f_nt(t1))
            elif x == 1:
                print("Discriminant is zero, the two solutions are:")
                print("\n".join([f_nt(t1), f_nt(t2)]))
            elif x == 2:
                f_complex: str = f_nt(t2) + " + i" + f_nt(t3)
                s_complex: str = f_nt(t2) + " - i" + f_nt(t3)
                print("Discriminant is strictly negative, "
                      "the real solution and two complex roots are:")
                print("\n".join([f_nt(t1), f_complex, s_complex]))
            elif x == 3:
                print("Discriminant is strictly positive, "
                      "the three real solutions are:")
                print("\n".join([f_nt(t1), f_nt(t2), f_nt(t3)]))
