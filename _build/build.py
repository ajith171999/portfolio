import re,sys
tpl=open(sys.argv[1],encoding='utf-8').read()
body=open('ajith_body.html',encoding='utf-8').read().replace("1.850 3.370-1.850 3.601 0 4.267 2.370","1.85 3.37-1.85 3.601 0 4.267 2.37")
style=tpl[tpl.index('<style>'):tpl.index('</style>')]
# only addition: balance a 4-button reach row (template layout assumed 5 buttons)
style+=".reach .btn:nth-child(3),.reach .btn:nth-child(4){grid-column:span 3}@media(max-width:640px){.reach .btn:nth-child(3),.reach .btn:nth-child(4){grid-column:auto}}\n"
script=tpl[tpl.index('<script>'):tpl.index('</script>')+9]
head=('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
 '<title>Ajith E | Senior Software Engineer (Java Full Stack)</title>'
 '<meta name="description" content="Ajith E, Senior Software Engineer (Java Full Stack), Bangalore. 4+ years building pharmaceutical MES software with Java, Spring Boot, Hibernate, Angular and MySQL, including shop-floor equipment integration.">'
 '<meta property="og:title" content="Ajith E | Senior Software Engineer (Java Full Stack)">'
 '<meta property="og:description" content="Java, Spring Boot, Hibernate, Angular 16/18, MySQL/PostgreSQL and equipment integration for pharmaceutical MES.">'
 '<meta property="og:type" content="website">'
 '<meta name="theme-color" content="#0e7490"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700;800&family=Source+Serif+4:wght@400;600&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">')
out=head+style+'</style><link rel="icon" type="image/svg+xml" href="favicon.svg"></head><body>'+body.strip()+script+'</body></html>\n'
for f in ['portfolio.html','index.html']:
    open(sys.argv[2]+'/'+f,'w',encoding='utf-8',newline='\n').write(out)
print(len(out))
