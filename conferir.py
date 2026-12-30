"""Confere fila.json antes do push: python3 conferir.py. Sai com erro se faltar algo."""
import json,re,os,sys,datetime
E=[];F=json.load(open('fila.json'));ids=set()
for v in F:
    i=v.get('id','?')
    if not re.fullmatch(r'[a-z0-9-]{3,80}',i) or i in ids:E.append(i+': id invalido ou repetido')
    ids.add(i)
    if not re.fullmatch(r'videos/[a-z0-9-]+\.mp4',v['arquivo']) or not os.path.exists(v['arquivo']):E.append(i+': arquivo nao existe')
    elif os.path.getsize(v['arquivo'])>90e6:E.append(i+': arquivo grande demais')
    if v['formato'] not in('short','regularVideo'):E.append(i+': formato')
    if len(v['titulo'])>100:E.append(i+': titulo longo')
    datetime.datetime.strptime(v['quando'],'%Y-%m-%dT%H:%M:%SZ')
    d=v.get('descricao','')
    if 'youtube' in v['canais'] and i.startswith('tk-'):
        if v['formato']!='short' or 'novyk.com.br\nLink clicável no perfil do canal.' not in d:E.append(i+': Shorts de curiosidade precisa ser short e ter novyk.com.br + Link clicável no perfil do canal')
    elif 'youtube' in v['canais'] and not i.startswith('001-'):
        if v['formato']!='regularVideo':E.append(i+': no YouTube o formato e regularVideo (deitado)')
        if not re.search(r'amazon\.com\.br/\S*tag=hostinger00ae-20|link\.amazon/',d):E.append(i+': falta link de afiliado da Amazon')
        if 'meli.la/' not in d:E.append(i+': falta link de afiliado do Mercado Livre')
        if 'https://novyk.com.br/' not in d:E.append(i+': falta link do site')
        if 'comiss' not in d:E.append(i+': falta o aviso de comissao')
        if len(d)>4500:E.append(i+': descricao longa')
        if '<' in d or '>' in d:E.append(i+': descricao com sinal proibido')
    if 'youtube' in v['canais'] and v['formato']=='regularVideo' and v['quando']>'2026-12-30' and not v.get('capa'):E.append(i+': falta a capa (campo capa)')
    if v.get('capa') and (not re.fullmatch(r'capas/[a-z0-9-]+\.jpg',v['capa']) or not os.path.exists(v['capa']) or os.path.getsize(v['capa'])>1900000):E.append(i+': capa invalida, ausente ou acima de 1,9 MB')
    if 'instagram' in v['canais'] and 'tiktok' not in v['canais'] and v['quando']>'2026-12-29':E.append(i+': falta o tiktok nos canais (todo video vai para YouTube, Instagram e TikTok)')
    if 'tiktok' in v['canais'] and len(v.get('legenda_tiktok') or v.get('legenda_reels',''))>2100:E.append(i+': legenda do TikTok longa')
    if 'instagram' in v['canais'] and len(v.get('legenda_reels',''))>2100:E.append(i+': legenda longa')
Y=[v['quando'][:10] for v in F if 'youtube' in v['canais']]
for d in set(Y):
    if Y.count(d)>1:E.append(d+': mais de um video no YouTube no mesmo dia (o Buffer aceita um)')
T=sorted(datetime.datetime.strptime(v['quando'],'%Y-%m-%dT%H:%M:%SZ') for v in F if 'youtube' in v['canais'] and v['quando']>'2026-12-29')
for a,b in zip(T,T[1:]):
    if (b-a).total_seconds()<86400:E.append(f'{b}: menos de 24 horas do video anterior no YouTube')
print('\n'.join(E) or f'ok: {len(F)} itens');sys.exit(bool(E))
