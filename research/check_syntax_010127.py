import py_compile, pathlib
py_compile.compile('research/verify_ready_fire_live_010127.py', doraise=True)
print('LIVE-SCRIPT SYNTAX OK')
s = pathlib.Path('research/verify_ready_fire_live_010127.py').read_text(encoding='utf-8')
print('Needle-Check:', 'BGBl. 2026 I Nr. 438' in s, '| URL-Basis:', 'region/{r}.html' in s)
