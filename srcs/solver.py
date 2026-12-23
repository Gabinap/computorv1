from .basics_op import ft_abs, ft_sqrt, ft_pow, ft_cbrt
from .display import note, paint, section, sign, step, val
from .poly import (EPS, Poly, degree, format_complex, format_number as f_n,
                   format_real)

PI = 3.141592653589793


def solve_deg1(a: float, b: float) -> float:
    section("Degree 1: a·X + b = 0")
    step("Coefficients:", f"a = {val(a)}, b = {val(b)}")
    x = (-b) / a
    step("X = -b / a", f"= {val(-b)} / {val(a)} = {val(x)}")
    return x


def solve_deg2(a: float, b: float, c: float) \
        -> tuple[float, float, float]:
    section("Degree 2: a·X² + b·X + c = 0")
    step("Coefficients:", f"a = {val(a)}, b = {val(b)}, c = {val(c)}")
    x = ft_pow(b, 2) - 4*a*c
    step("Δ = b² - 4ac", f"= {val(ft_pow(b, 2))} - {val(4*a*c)} = {val(x)}")
    if ft_abs(x) <= EPS:
        step("Δ = 0, one double root:", f"X = -b / 2a = {val(-b/(2*a))}")
        return (x, -b/(2*a), x)
    if x > 0:
        s1 = (-b + ft_sqrt(x)) / (2*a)
        s2 = (-b - ft_sqrt(x)) / (2*a)
        step("Δ > 0, √Δ =", val(ft_sqrt(x)))
        step("X₁ = (-b + √Δ) / 2a", f"= {val(s1)}")
        step("X₂ = (-b - √Δ) / 2a", f"= {val(s2)}")
        return (x, s1, s2)
    else:
        real = -b/(2*a)
        unreal = ft_sqrt(-x)/ft_abs(2*a)
        step("Δ < 0, √Δ = i·√(-Δ) =", f"i·{val(ft_sqrt(-x))}")
        step("Real part -b / 2a", f"= {val(real)}")
        step("Imaginary part √(-Δ) / |2a|", f"= {val(unreal)}")
        return (x, real, unreal)


def solve_deg3(a: float, b: float, c: float, d: float) \
        -> tuple[int, float, float, float]:
    # p = (3ac - b²) / (3a²)
    p = (3*a*c - ft_pow(b, 2)) / (3*ft_pow(a, 2))

    # q = (2b³ - 9abc + 27a²d) / (27a³)
    q = (2*ft_pow(b, 3) - 9*a*b*c + 27*ft_pow(a, 2)*d) / (27*ft_pow(a, 3))

    # discriminant = Δ = -(4p³ + 27q²)
    delta = -(4*ft_pow(p, 3) + 27*ft_pow(q, 2))

    section("Degree 3: a·X³ + b·X² + c·X + d = 0")
    step("Coefficients:",
         f"a = {val(a)}, b = {val(b)}, c = {val(c)}, d = {val(d)}")
    step("Change of variable X = t - b/3a", f"= t + {val(-b/(3*a))}")
    note("removes the X² term: t³ + p·t + q = 0")
    step("p = (3ac - b²) / 3a²", f"= {val(p)}")
    step("q = (2b³ - 9abc + 27a²d) / 27a³", f"= {val(q)}")
    step("Δ = -(4p³ + 27q²)", f"= {val(delta)}")

    def root_formula(t: float) -> float:
        return t - b/(3*a)

    # one (1 triple root) or two roots (1 simple and 1 double)
    if ft_abs(delta) <= EPS:
        if ft_abs(q) <= EPS and ft_abs(p) <= EPS:
            t = 0
            step("Δ = 0 and p = q = 0:", "t³ = 0, so t = 0 (triple root)")
            step("X = t - b/3a", f"= {val(root_formula(t))}")
            return (0, root_formula(t), 0.0, 0.0)
        t1 = 3*q/p
        t2 = -3*q/(2*p)
        step("Δ = 0, simple root t = 3q/p", f"= {val(t1)}")
        step("Δ = 0, double root t = -3q/2p", f"= {val(t2)}")
        step("X = t - b/3a", f"= {val(root_formula(t1))} (simple), "
             f"{val(root_formula(t2))} (double)")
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
        step("Δ < 0, Cardan: D = q²/4 + p³/27", f"= {val(D)}")
        step("u = ∛(-q/2 + √D)", f"= {val(u)}")
        step("v = ∛(-q/2 - √D)", f"= {val(v)}")
        step("Real root t = u + v", f"= {val(t1)}")
        step("Complex roots t = -(u+v)/2 ± i·(√3/2)(u - v)",
             f"= {val(t_real_part)} ± i·{val(t_imag_part)}")
        step("X = t - b/3a", f"= {val(root_formula(t1))}, "
             f"{val(root_formula(t_real_part))} ± i·{val(t_imag_part)}")
        note("the shift -b/3a is real: only the real part moves")

        return (2, root_formula(t1),
                root_formula(t_real_part), t_imag_part)

    # delta > 0: 3 reals roots
    else:
        # On suppose Δ > 0 pour le cubique déprimé P(t) = t³ + pt + q,
        #  donc p < 0
        def P(t: float) -> float:
            return ft_pow(t, 3) + p*t + q
        # 1st step, critics points
        #  m = √(-p/3). La dérivée 3t² + p s'annule en -m et en +m
        m = ft_sqrt(-p/3)
        step("Δ > 0, three real roots: bisection.", "")
        step("Extrema of P(t) at ±m, m = √(-p/3)", f"= {val(m)}")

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
        res: list[float] = []
        for k, (lo, hi) in enumerate(intervals, 1):
            step(f"I{k} = [{f_n(lo, True)}, {f_n(hi, True)}]",
                 f"P(lo) {sign(P(lo))}, P(hi) {sign(P(hi))}")
            for i in range(62):
                mid = (lo + hi) / 2
                if (P(mid) > 0) == (P(lo) > 0):
                    # Pas de changement de signe entre lo et mid,
                    #  donc la racine est entre mid et hi.
                    lo = mid
                    kept = "lo = mid"
                else:
                    hi = mid
                    kept = "hi = mid"
                if i < 3:
                    note(f"#{i + 1}: mid = {f_n(mid, True)}, "
                         f"P(mid) {'+' if P(mid) > 0 else '-'} -> {kept}")
            note("... 62 halvings in total")

            # 4th step, return to x.
            #  Quand l'intervalle est assez fin,
            #  prends son milieu, puis ajoute -b/(3a).
            res.append((lo + hi) / 2 + (-b/(3*a)))
            step(f"   t{k} =", f"{val((lo + hi) / 2)}, "
                 f"X = t - b/3a = {val(res[-1])}")

        return (3, res[0], res[1], res[2])



def solve(poly: Poly) -> None:
    d = degree(poly)
    if d == 0:
        c = poly.get(0, 0)
        section("Degree 0: no X left")
        step("The equation is", f"{val(c)} = 0, "
             f"{'true for every X' if ft_abs(c) < EPS else 'never true'}")
        if ft_abs(c) < EPS:
            print("Any real number is a solution.")
        else:
            print("No solution.")
    elif d > 3:
        print(
            "The polynomial degree is strictly greater than 3, I can't solve.")
    else:
        coeffs = [poly.get(k, 0) for k in range(d, -1, -1)]

        def f_nt(n: float) -> str:
            """Real solution, colored: '-0.25 (-1/4)'."""
            return paint(format_real(n), "ok")

        def f_cx(re: float, im: float) -> list[str]:
            """Both conjugates, colored: ['-1/5 + 2i/5', '-1/5 - 2i/5']."""
            return [paint(z, "ok") for z in format_complex(re, im)]

        if d == 1:
            print("The solution is:")
            print(f_nt(solve_deg1(*coeffs)))
        elif d == 2:
            x, r, ur = solve_deg2(*coeffs)
            if ft_abs(x) <= EPS:
                print("The solution is:")
                print(f_nt(r))
            elif x < 0:
                print("Discriminant is strictly negative, "
                      "the two solutions are:")
                print("\n".join(f_cx(r, ur)))
            else:
                print("Discriminant is strictly positive, "
                      "the two solutions are:")
                print(f_nt(r))
                print(f_nt(ur))
        else:
            x, t1, t2, t3 = solve_deg3(*coeffs)
            if x == 0:
                print("Discriminant is zero (p and q as well), "
                      "the solution is:")
                print(f_nt(t1) + " (triple)")
            elif x == 1:
                print("Discriminant is zero, the two solutions are:")
                print("\n".join([f_nt(t1) + " (simple)",
                                 f_nt(t2) + " (double)"]))
            elif x == 2:
                print("Discriminant is strictly negative, "
                      "the real solution and two complex roots are:")
                print("\n".join([f_nt(t1), *f_cx(t2, t3)]))
            elif x == 3:
                print("Discriminant is strictly positive, "
                      "the three real solutions are:")
                print("\n".join([f_nt(t1), f_nt(t2), f_nt(t3)]))
