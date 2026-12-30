import json,soundfile as sf,numpy as np,os,sys
from kokoro_onnx import Kokoro
U=("novyk.com.br","nóvic, ponto com, ponto bê érre")
V={
'w1':[
("i5 ou i7: qual você compraria? Antes de responder, olha o número que vem depois.","I cinco, ou i sete: qual você compraria? Antes de responder, olha o número que vem depois."),
("Um i7 de 4 anos atrás parece promoção. Mas pode ser armadilha.","Um i sete de quatro anos atrás parece promoção. Mas pode ser armadilha."),
("Aqui: i5-13420. O 13 é a geração. Quanto maior, mais novo.","Aqui: i cinco, treze, quatro, vinte. O treze é a geração. Quanto maior, mais novo."),
("Então, primeiro a geração. Só depois a linha: i3, i5 ou i7.","Então, primeiro a geração. Só depois a linha: i três, i cinco, ou i sete."),
("E o erro mais comum: pagar caro no chip e economizar na memória. Aí ele trava, com o chip parado.","E o erro mais comum: pagar caro no chip, e economizar na memória. Aí ele trava, com o chip parado."),
("O seu é i3, i5 ou i7? Comenta! Monte seu PC de graça no site: "+U[0],"O seu é i três, i cinco, ou i sete? Comenta! Monte seu pê cê de graça no site: "+U[1]+".")],
'w2':[
("8 ou 16 GB de memória no PC: qual você escolheria?","Oito, ou dezesseis gigas de memória no pê cê: qual você escolheria?"),
("Mais memória não deixa o PC mais rápido. No final, eu digo quando vale pagar.","Mais memória não deixa o pê cê mais rápido. No final, eu digo quando vale pagar."),
("Pensa numa mesa. A memória é o tamanho dela: quanto cabe aberto ao mesmo tempo.","Pensa numa mesa. A memória é o tamanho dela: quanto cabe aberto ao mesmo tempo."),
("Com 8, dá para navegar, estudar e usar planilha. Abriu coisa demais? Trava.","Com oito, dá para navegar, estudar e usar planilha. Abriu coisa demais? Trava."),
("Com 16, sobra espaço para muitas abas, videochamada e jogo.","Com dezesseis, sobra espaço para muitas abas, videochamada, e jogo."),
("Vale pagar se a memória do seu vive cheia. E atenção: em notebook fino, ela pode ser soldada. Não dá para trocar depois.","Vale pagar se a memória do seu vive cheia. E atenção: em notebook fino, ela pode ser soldada. Não dá para trocar depois."),
("Quanto tem o seu? Comenta! Monte seu PC de graça no site: "+U[0],"Quanto tem o seu? Comenta! Monte seu pê cê de graça no site: "+U[1]+".")],
'w3':[
("Você comprou 128 GB. Mas nunca vai usar 128. Sabe para onde foi o resto?","Você comprou cento e vinte e oito gigas. Mas nunca vai usar cento e vinte e oito. Sabe para onde foi o resto?"),
("Uma parte some na conta: a fábrica conta o giga de um jeito, e o celular, de outro. Lá se vão 7%.","Uma parte some na conta: a fábrica conta o giga de um jeito, e o celular, de outro. Lá se vão sete por cento."),
("Outra parte é do sistema e dos aplicativos que já vêm nele. Sobram uns 110.","Outra parte é do sistema, e dos aplicativos que já vêm nele. Sobram uns cento e dez."),
("E você não deve encher tudo: celular lotado fica lento. Deixe um espaço livre.","E você não deve encher tudo: celular lotado fica lento. Deixe um espaço livre."),
("Resultado: uns 94 para você. E 1 hora de vídeo em 4K come 20.","Resultado: uns noventa e quatro para você. E uma hora de vídeo em quatro cá come vinte."),
("Grava muito, ou vai ficar anos com ele? Pense em 256.","Grava muito, ou vai ficar anos com ele? Pense em duzentos e cinquenta e seis."),
("Quanto sobra no seu agora? Comenta! A tabela completa está no site: "+U[0],"Quanto sobra no seu agora? Comenta! A tabela completa está no site: "+U[1]+".")],
'w4':[
("Esse celular diz 12 GB de RAM. Mas só 4 são de verdade.","Esse celular diz doze gigas de rã. Mas só quatro são de verdade."),
("E está escrito no anúncio, em letra pequena. Já te mostro onde olhar.","E está escrito no anúncio, em letra pequena. Já te mostro onde olhar."),
("4 é a memória real. Os outros 8 são RAM virtual: um pedaço emprestado do armazenamento.","Quatro é a memória real. Os outros oito são rã virtual: um pedaço emprestado do armazenamento."),
("Só que ele é bem mais lento. Não deixa o celular mais rápido, e ainda ocupa seu espaço.","Só que ele é bem mais lento. Não deixa o celular mais rápido, e ainda ocupa seu espaço."),
("Na hora de comparar, procure: RAM física. O número que vale é esse.","Na hora de comparar, procure: rã física. O número que vale é esse."),
("Para mensagem e vídeo, 4 dá conta. Para jogo pesado, procure 8 de verdade.","Para mensagem e vídeo, quatro dá conta. Para jogo pesado, procure oito de verdade."),
("Você já caiu nessa? Comenta! O guia completo está no site: "+U[0],"Você já caiu nessa? Comenta! O guia completo está no site: "+U[1]+".")],
'w5':[
("Internet de satélite ligada num power bank. Quantas horas você acha que dura?","Internet de satélite, ligada num páuer bénk. Quantas horas você acha que dura?"),
("A Starlink Mini gasta de 20 a 40 watts. Mas tem uma pegadinha no final.","A istárlinc míni gasta de vinte a quarenta uóts. Mas tem uma pegadinha no final."),
("Num power bank de 20 mil, dá umas 2 horas.","Num páuer bénk de vinte mil, dá umas duas horas."),
("Numa bateria estacionária de 100 ampères, umas 17 horas.","Numa bateria estacionária de cem ampéres, umas dezessete horas."),
("A pegadinha: o power bank precisa ter saída de 100 watts. Com um de 65, ela não funciona.","A pegadinha: o páuer bénk precisa ter saída de cem uóts. Com um de sessenta e cinco, ela não funciona."),
("Qual bateria você tem? Comenta! Calcule a sua de graça no site: "+U[0],"Qual bateria você tem? Comenta! Calcule a sua de graça no site: "+U[1]+".")]}
json.dump({k:[a for a,_ in v] for k,v in V.items()},open('textoB.json','w'),ensure_ascii=False)
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
for v in (sys.argv[1:] or V):
    os.makedirs(v,exist_ok=True);dur=[];env=[]
    for i,(a,b) in enumerate(V[v]):
        x,sr=k.create(b,voice='pf_dora',speed=1.12,lang='pt-br');q=np.where(abs(x)>.01)[0];x=x[max(0,q[0]-300):q[-1]+1200]
        sf.write(f'{v}/v{i}.wav',x,sr);dur.append(len(x)/sr);n=sr//30;env.append([round(float(np.sqrt(np.mean(x[j:j+n]**2))),3) for j in range(0,len(x),n)])
    json.dump({'dur':dur,'env':env,'txt':[a for a,_ in V[v]]},open(f'{v}/dur.json','w'));print(v,[round(d,1) for d in dur],round(sum(dur),1))
