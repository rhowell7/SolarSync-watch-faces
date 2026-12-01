# name, latitude, longitude, standard UTC offset (hours), IANA zone (used only by the tests)
E_, C_, M_, P_ = 'America/New_York', 'America/Chicago', 'America/Denver', 'America/Los_Angeles'
CITIES = [
    ('Detroit', 42.3314, -83.0458, -5, 'America/Detroit'), ('Okeechobee', 27.2439, -80.8298, -5, E_),
    ('Albuquerque', 35.0844, -106.6504, -7, M_), ('Anchorage', 61.2181, -149.9003, -9, 'America/Anchorage'),
    ('Atlanta', 33.7490, -84.3880, -5, E_), ('Austin', 30.2672, -97.7431, -6, C_),
    ('Boston', 42.3601, -71.0589, -5, E_), ('Charlotte', 35.2271, -80.8431, -5, E_),
    ('Chicago', 41.8781, -87.6298, -6, C_), ('Cleveland', 41.4993, -81.6944, -5, E_),
    ('Dallas', 32.7767, -96.7970, -6, C_), ('Denver', 39.7392, -104.9903, -7, M_),
    ('Honolulu', 21.3069, -157.8583, -10, 'Pacific/Honolulu'), ('Houston', 29.7604, -95.3698, -6, C_),
    ('Kansas City', 39.0997, -94.5786, -6, C_), ('Las Vegas', 36.1699, -115.1398, -8, P_),
    ('Los Angeles', 34.0522, -118.2437, -8, P_), ('Miami', 25.7617, -80.1918, -5, E_),
    ('Minneapolis', 44.9778, -93.2650, -6, C_), ('Nashville', 36.1627, -86.7816, -6, C_),
    ('New Orleans', 29.9511, -90.0715, -6, C_), ('New York', 40.7128, -74.0060, -5, E_),
    ('Philadelphia', 39.9526, -75.1652, -5, E_), ('Phoenix', 33.4484, -112.0740, -7, 'America/Phoenix'),
    ('Pittsburgh', 40.4406, -79.9959, -5, E_), ('Portland', 45.5152, -122.6784, -8, P_),
    ('Salt Lake City', 40.7608, -111.8910, -7, M_), ('San Francisco', 37.7749, -122.4194, -8, P_),
    ('Seattle', 47.6062, -122.3321, -8, P_), ('Washington DC', 38.9072, -77.0369, -5, E_),
]
