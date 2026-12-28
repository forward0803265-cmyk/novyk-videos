import json,soundfile as sf,numpy as np,os,sys
from kokoro_onnx import Kokoro
U=("novyk.com.br","nóvic, ponto com, ponto bê érre")
V={
'v1':[
("Power bank de 10.000. Celular de 5.000. Dá duas cargas? Não dá.","Páuer bénk de dez mil. Celular de cinco mil. Dá duas cargas? Não dá."),
("Dá uma, e mais um pouquinho. E não é defeito. No final, faço a conta com você.","Dá uma, e mais um pouquinho. E não é defeito. No final, faço a conta com você."),
("O número da caixa é medido na bateria de dentro, que trabalha perto de 3,7 volts.","O número da caixa é medido na bateria de dentro, que trabalha perto de três vírgula sete volts."),
("Só que a saída USB entrega 5 volts ou mais. Nessa troca, o número encolhe.","Só que a saída u ésse bê entrega cinco volts ou mais. Nessa troca, o número encolhe."),
("E mais um pouco vira calor. Dos 10.000, chegam de 6 a 7 mil no celular.","E mais um pouco vira calor. Dos dez mil, chegam de seis a sete mil no celular."),
("Agora, a conta: número da caixa, vezes 0,65, dividido pela bateria do celular.","Agora, a conta: número da caixa, vezes zero vírgula sessenta e cinco, dividido pela bateria do celular."),
("Quer duas cargas cheias? Procure 20.000.","Quer duas cargas cheias? Procure vinte mil."),
("O seu é de quanto? Comenta! A tabela pronta está no site: "+U[0],"O seu é de quanto? Comenta! A tabela pronta está no site: "+U[1]+".")],
'v2':[
("Celular caiu na água. Arroz ou ventilador? Se você falou arroz, cuidado.","Celular caiu na água. Arroz, ou ventilador? Se você falou arroz, cuidado."),
("A própria Apple manda não usar arroz: pedacinhos dele podem entrar no aparelho.","A própria Épou manda não usar arroz: pedacinhos dele podem entrar no aparelho."),
("E tem um erro pior: colocar para carregar. Água com energia corrói os contatos.","E tem um erro pior: colocar para carregar. Água com energia corrói os contatos."),
("O certo: desligue na hora. Tire a capa, o cabo e a bandeja do chip.","O certo: desligue na hora. Tire a capa, o cabo, e a bandeja do chip."),
("Seque por fora. Entrada do carregador para baixo e batidinhas leves.","Seque por fora. Entrada do carregador para baixo, e batidinhas leves."),
("Depois, em pé, no vento do ventilador. Pode levar até 24 horas.","Depois, em pé, no vento do ventilador. Pode levar até vinte e quatro horas."),
("Salva este vídeo para a hora do susto. O passo a passo está no site: "+U[0],"Salva este vídeo para a hora do susto. O passo a passo está no site: "+U[1]+".")],
'v3':[
("Seu Wi-Fi aparece duas vezes: um normal e um 5G. Qual você usa?","Seu uai fai aparece duas vezes: um normal, e um cinco gê. Qual você usa?"),
("Primeiro: esse 5G não é o 5G do celular. É só o tipo de sinal do roteador.","Primeiro: esse cinco gê não é o cinco gê do celular. É só o tipo de sinal do roteador."),
("O 5G é o mais rápido. Mas sofre com parede e perde força longe.","O cinco gê é o mais rápido. Mas sofre com parede, e perde força longe."),
("O normal, de 2,4, é mais lento. Mas passa melhor pela parede e chega longe.","O normal, de dois vírgula quatro, é mais lento. Mas passa melhor pela parede, e chega longe."),
("Então, grava aí: perto do roteador, 5G. No quarto do fundo, 2,4.","Então, grava aí: perto do roteador, cinco gê. No quarto do fundo, dois vírgula quatro."),
("Só aparece um nome? O roteador escolhe sozinho. E nem sempre acerta.","Só aparece um nome? O roteador escolhe sozinho. E nem sempre acerta."),
("Olha agora: qual você está usando? Comenta! Wi-Fi lento? A solução está no site: "+U[0],"Olha agora: qual você está usando? Comenta! Uai fai lento? A solução está no site: "+U[1]+".")],
'v4':[
("Um projetor diz 8.000 lumens. O outro, só 1.000 ANSI. Qual ilumina mais?","Um projetor diz oito mil lúmens. O outro, só mil ânsi. Qual ilumina mais?"),
("Provavelmente, o de 1.000. E no final tem a pergunta para fazer ao vendedor.","Provavelmente, o de mil. E no final, tem a pergunta para fazer ao vendedor."),
("ANSI tem regra: medem o brilho em 9 pontos da imagem e tiram a média.","Ânsi tem regra: medem o brilho em nove pontos da imagem, e tiram a média."),
("Já lumens, sozinho, cada um calcula como quer. Muitas vezes medem a lâmpada, não a imagem.","Já lúmens, sozinho, cada um calcula como quer. Muitas vezes, medem a lâmpada, não a imagem."),
("Por isso, os 8.000 da caixa costumam virar algumas centenas. Acendeu a luz, a imagem some.","Por isso, os oito mil da caixa costumam virar algumas centenas. Acendeu a luz, a imagem some."),
("Então pergunte: quantos ANSI lumens? Se enrolar, você já tem a resposta.","Então pergunte: quantos ânsi lúmens? Se enrolar, você já tem a resposta."),
("Você cairia nessa? Comenta! O guia completo está no site: "+U[0],"Você cairia nessa? Comenta! O guia completo está no site: "+U[1]+".")]}
json.dump({k:[a for a,_ in v] for k,v in V.items()},open('texto.json','w'),ensure_ascii=False)
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
for v in (sys.argv[1:] or V):
    os.makedirs(v,exist_ok=True);dur=[];env=[]
    for i,(a,b) in enumerate(V[v]):
        x,sr=k.create(b,voice='pf_dora',speed=1.12,lang='pt-br');q=np.where(abs(x)>.01)[0];x=x[max(0,q[0]-300):q[-1]+1200]
        sf.write(f'{v}/v{i}.wav',x,sr);dur.append(len(x)/sr);n=sr//30;env.append([round(float(np.sqrt(np.mean(x[j:j+n]**2))),3) for j in range(0,len(x),n)])
    json.dump({'dur':dur,'env':env,'txt':[a for a,_ in V[v]]},open(f'{v}/dur.json','w'));print(v,[round(d,1) for d in dur],round(sum(dur),1))
