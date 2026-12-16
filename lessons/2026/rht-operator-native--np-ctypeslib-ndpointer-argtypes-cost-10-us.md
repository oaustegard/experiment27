+++
id = "rht-operator-native--np-ctypeslib-ndpointer-argtypes-cost-10-us"
kind = "gotcha"
title = "`np.ctypeslib.ndpointer` argtypes cost ~10 us per call"
source = "2026:rht-operator-native"
origin = "oaustegard/experiments@4625759a147e:METHODS.md:4330"
section = "Cache and measurement hygiene"
tags = []
supersedes = []
+++
- **`np.ctypeslib.ndpointer` argtypes cost ~10 us per call.** For a
  microsecond kernel that is the whole single-query latency; pass
  `arr.ctypes.data` as `c_void_p` and check dtype and contiguity once in
  Python. (`rht-operator-native/ERRORS.md` #4)
