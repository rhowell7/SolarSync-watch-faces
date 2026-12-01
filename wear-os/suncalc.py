"""NOAA sunrise/sunset equations, and a compact Fourier fit a watch face can evaluate."""
import datetime as dt, math
W = 0.0172024  # 2*pi/365.25


def noaa(date, lat, lon):
    """(sunrise, sunset) in minutes after 00:00 UTC; may fall outside 0..1440."""
    out = []
    for sign, t in ((1, .25), (-1, .75)):
        for _ in range(4):
            T = (date.toordinal() + 1721424.5 + t - lon / 360 - 2451545) / 36525
            L = math.radians((280.46646 + T * (36000.76983 + .0003032 * T)) % 360)
            M = math.radians(357.52911 + T * (35999.05029 - .0001537 * T))
            e = .016708634 - T * .000042037
            C = math.sin(M) * (1.914602 - T * .004817) + math.sin(2 * M) * .019993 + math.sin(3 * M) * .000289
            om = math.radians(125.04 - 1934.136 * T)
            lam = L + math.radians(C - .00569 - .00478 * math.sin(om))
            ob = math.radians(23.439291 - .0130042 * T + .00256 * math.cos(om))
            dec = math.asin(math.sin(ob) * math.sin(lam))
            y = math.tan(ob / 2) ** 2
            eq = 4 * math.degrees(y * math.sin(2 * L) - 2 * e * math.sin(M) + 4 * e * y * math.sin(M) * math.cos(2 * L)
                                  - .5 * y * y * math.sin(4 * L) - 1.25 * e * e * math.sin(2 * M))
            p = math.radians(lat)
            H = math.degrees(math.acos(math.cos(math.radians(90.833)) / (math.cos(p) * math.cos(dec)) - math.tan(p) * math.tan(dec)))
            m = 720 - eq - sign * 4 * H
            t = m / 1440
        out.append(m - 4 * lon)
    return out


def days():
    return [dt.date(2026, 1, 1) + dt.timedelta(i) for i in range(1461)]


def fit(points, k):
    """Least squares: [(day_of_year, value)] -> (constant, [(amplitude, phase), ...])."""
    n = 2 * k + 1
    A = [[0.0] * (n + 1) for _ in range(n)]
    for x, y in points:
        r = [1.0] + [f(j * W * x) for j in range(1, k + 1) for f in (math.cos, math.sin)]
        for i in range(n):
            for j in range(n):
                A[i][j] += r[i] * r[j]
            A[i][n] += r[i] * y
    for i in range(n):
        p = max(range(i, n), key=lambda q: abs(A[q][i]))
        A[i], A[p] = A[p], A[i]
        for q in range(n):
            if q != i:
                z = A[q][i] / A[i][i]
                A[q] = [a - z * b for a, b in zip(A[q], A[i])]
    c = [A[i][n] / A[i][i] for i in range(n)]
    return c[0], [(math.hypot(c[2*j-1], c[2*j]), math.atan2(c[2*j-1], c[2*j]) % (2 * math.pi)) for j in range(1, k + 1)]


def expression(lat, lon, std, which, k):
    """Watch Face Format expression: local minutes after midnight (rounded by +0.5)."""
    pts = [(d.timetuple().tm_yday, noaa(d, lat, lon)[which]) for d in days()]
    c, terms = fit(pts, k)
    s = ''.join('+%.2f*sin(%.7f*[DAY_OF_YEAR]+%.4f)' % (a, (j + 1) * W, p) for j, (a, p) in enumerate(terms))
    return '(%.2f%s+60*[IS_DAYLIGHT_SAVING_TIME])' % (c + .5 + 60 * std, s)
