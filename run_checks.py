"""Run the optional finite checks in a standard Python interpreter."""
from pathlib import Path
import runpy
if not __debug__:
    raise SystemExit('Enable assertions by running Python without -O.')
for script in sorted((Path(__file__).resolve().parent/'tests').glob('check_*.py')):
    print('\n'+script.name)
    runpy.run_path(str(script),run_name='__main__')
