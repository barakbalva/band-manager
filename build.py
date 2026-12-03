import json, datetime, re
app = open('src/app.html').read()
srv = open('src/server.js').read()
ver = datetime.datetime.now(datetime.timezone.utc).strftime('%Y.%m.%d-%H%M')
import base64
icons = {n: base64.b64encode(open(f'src/icons/icon-{n}.png','rb').read()).decode() for n in (180, 192, 512)}
legal = open('src/legal.js').read().replace('export function', 'function')
out = srv.replace('/*__LEGAL__*/', legal).replace('__APP_HTML__', json.dumps(app)).replace('__VERSION__', ver).replace('__ICONS__', json.dumps(icons)).replace('__SITE_HTML__', json.dumps(open('src/site/index.html').read())).replace('__SITE_LOGO__', json.dumps(base64.b64encode(open('src/site/logo.png','rb').read()).decode()))
open('worker.js','w').write(out)
print('worker.js', len(out), 'bytes, version', ver)
