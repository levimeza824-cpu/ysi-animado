import os, sys
_D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(1, _D); __file__ = os.path.join(_D, "plan.py")
exec(compile(open(__file__).read(), __file__, "exec"))
