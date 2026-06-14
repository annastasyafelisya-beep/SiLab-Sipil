import glob, re

classes = set()
for f in glob.glob('*.html'):
    content = open(f, encoding='utf-8').read()
    for match in re.findall(r'class=[\'\"]([^\'\"]+)[\'\"]', content):
        classes.update(match.split())

colors = set()
spacings = set()
for c in classes:
    if c.startswith(('bg-', 'text-', 'border-', 'ring-')):
        color = c.split('-')[1:]
        colors.add('-'.join(color))
    if c.startswith(('p-', 'px-', 'py-', 'pt-', 'pb-', 'm-', 'mx-', 'my-', 'mt-', 'mb-', 'gap-', 'w-', 'h-')):
        val = c.split('-')[-1]
        if not val.isdigit() and val not in ('full', 'screen', 'auto', 'px', 'min', 'max', 'fit'):
            spacings.add(val)

print('Colors:', sorted(list(colors)))
print('Spacings:', sorted(list(spacings)))
