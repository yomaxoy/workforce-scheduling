# setup.py
import PyInstaller.__main__
import os
import sys

# PyInstaller konfigurieren
PyInstaller.__main__.run([
    'main.py',
    '--name=WorkforceScheduling',
    '--onefile',
    '--windowed',
    '--add-data=database/db_schema.sql;database',  # Windows-Pfadsyntax
    # '--add-data=database/db_schema.sql:database',  # Unix-Pfadsyntax (macOS/Linux)
    '--hidden-import=jpype',
    '--hidden-import=jpype._core',
    '--hidden-import=jpype._jvmfinder',
    '--hidden-import=optapy',
    '--hidden-import=optapy.config',
    '--hidden-import=optapy.config.solver',
    '--hidden-import=optapy.config.solver.termination',
    '--hidden-import=optapy.constraint',
    '--hidden-import=optapy.score',
    '--hidden-import=optapy.types',
    '--collect-all=optapy',
    '--collect-all=jpype',
    '--collect-submodules=jpype',
    '--collect-submodules=optapy',
    '--copy-metadata=optapy',
    '--copy-metadata=JPype1',
    '--add-binary=%s;.' % os.path.join(sys.prefix, 'Lib', 'site-packages', 'jpype', '_jvm', '*.dll'),  # Windows
    '--clean',
])