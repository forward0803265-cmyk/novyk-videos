# [legenda com | nas quebras, texto para a voz com | nas mesmas quebras]
import json
L=[
["Tablet ou notebook?|Três perguntas decidem por você.","Táblet ou nôutibúk?|Três perguntas decidem por você."],
["O tablet é ótimo para consumir|e desajeitado para produzir.|O notebook é o contrário.","O táblet é ótimo para consumir,|e desajeitado para produzir.|O nôutibúk é o contrário."],
["Pergunta 1: você vai escrever muito?|Trabalho de faculdade, relatório, texto longo?|Vá de notebook.","Pergunta um: você vai escrever muito?|Trabalho de faculdade, relatório, texto longo?|Vá de nôutibúk."],
["No tablet, o problema não é só o teclado.|É selecionar, copiar de uma fonte,|colar em outra e abrir a referência ao lado.","No táblet, o problema não é só o teclado.|É selecionar, copiar de uma fonte,|colar em outra, e abrir a referência ao lado."],
["Pergunta 2: precisa de um programa específico?|Muitos de engenharia, estatística,|contabilidade e edição|não têm versão para tablet,|ou têm uma versão reduzida.|Confira antes de comprar.","Pergunta dois: precisa de um programa específico?|Muitos de engenharia, estatística,|contabilidade e edição,|não têm versão para táblet,|ou têm uma versão reduzida.|Confira antes de comprar."],
["Pergunta 3: passa mais tempo lendo,|assistindo e navegando?|Aí é tablet: mais leve, liga na hora|e é bom para ler deitado.","Pergunta três: passa mais tempo lendo,|assistindo e navegando?|Aí é táblet: mais leve, liga na hora,|e é bom para ler deitado."],
["E, com a caneta,|você anota à mão em cima do PDF.","E, com a caneta,|você anota à mão em cima do pê dê éfe."],
["Cuidado com a armadilha:|tablet, mais teclado, mais caneta|pode custar o mesmo|que um notebook de entrada.","Cuidado com a armadilha:|táblet, mais teclado, mais caneta,|pode custar o mesmo|que um nôutibúk de entrada."],
["E o meio-termo? O notebook 2 em 1,|com tela que gira, é notebook de verdade,|mas é mais pesado que um tablet.","E o meio termo? O nôutibúk dois em um,|com tela que gira, é nôutibúk de verdade,|mas é mais pesado que um táblet."],
["Resumindo: vai produzir? Notebook.|Vai consumir? Tablet.|Qual é o seu caso? Comente.","Resumindo: vai produzir? Nôutibúk.|Vai consumir? Táblet.|Qual é o seu caso? Comente."],
["O guia completo está em|novyk.com.br.","O guia completo está em|nóvic, ponto com, ponto bê érre."]]
json.dump([[a.replace('|',' '),b.replace('|',' ')] for a,b in L],open('falas.json','w'),ensure_ascii=False,indent=1)
