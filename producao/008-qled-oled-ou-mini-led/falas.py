# [legenda com | nas quebras, texto para a voz com | nas mesmas quebras]
import json
L=[
["QLED, OLED ou Mini LED?|A luz da sua sala decide.","Quê léd, oléd, ou míni léd?|A luz da sua sala decide."],
["QLED e OLED têm uma letra de diferença|e funcionam de formas opostas.","Quê léd e oléd têm uma letra de diferença,|e funcionam de formas opostas."],
["QLED é um painel com luz por trás|e uma camada de pontos quânticos,|que melhora a cor.","Quê léd é um painel com luz por trás,|e uma camada de pontos quânticos,|que melhora a cor."],
["O Mini LED também tem luz por trás,|mas com LEDs muito menores|e em mais zonas.|Controla melhor o claro e o escuro.","O míni léd também tem luz por trás,|mas com léds muito menores,|e em mais zonas.|Controla melhor o claro e o escuro."],
["No OLED, cada ponto da tela|gera a própria luz e pode se apagar.|Por isso o preto é absoluto.","No oléd, cada ponto da tela|gera a própria luz, e pode se apagar.|Por isso o preto é absoluto."],
["Sala clara, com janela,|e TV ligada de dia?|Mini LED é a melhor opção:|o brilho alto vence o reflexo.","Sala clara, com janela,|e tevê ligada de dia?|Míni léd é a melhor opção:|o brilho alto vence o reflexo."],
["Sala escura,|com filme e série à noite?|Vá de OLED.","Sala escura,|com filme e série à noite?|Vá de oléd."],
["Sofá em L, com gente vendo de lado?|OLED também: a cor não desbota.","Sofá em éle, com gente vendo de lado?|Oléd também: a cor não desbota."],
["Usa de dia e de noite?|Mini LED é o meio-termo mais seguro.","Usa de dia e de noite?|Míni léd é o meio termo mais seguro."],
["Só um cuidado com o OLED:|imagem parada por muitas horas, todo dia,|pode marcar a tela.|Em uso variado, o risco é baixo.","Só um cuidado com o oléd:|imagem parada por muitas horas, todo dia,|pode marcar a tela.|Em uso variado, o risco é baixo."],
["Resumindo: sala clara ou uso misto, Mini LED.|Sala escura ou sofá em L, OLED.|Como é a sua sala? Comente.","Resumindo: sala clara, ou uso misto, míni léd.|Sala escura, ou sofá em éle, oléd.|Como é a sua sala? Comente."],
["O guia completo está em|novyk.com.br.","O guia completo está em|nóvic, ponto com, ponto bê érre."]]
json.dump([[a.replace('|',' '),b.replace('|',' ')] for a,b in L],open('falas.json','w'),ensure_ascii=False,indent=1)
