from cx_Freeze import setup, Executable

# Dependencies are automatically detected, but it might need
# fine tuning.
build_options = {
    'packages': ['tkinter', 'networkx', 'matplotlib', 'matplotlib.backends.backend_tkagg'],
    'excludes': [],
}

base = 'gui'

executables = [
    Executable('MST.py', base=base)
]

setup(name='MST',
      version = '1',
      description = 'MST app',
      options = {'build_exe': build_options},
      executables = executables)
