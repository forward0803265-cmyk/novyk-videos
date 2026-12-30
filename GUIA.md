# Como produzir os vídeos (4 por semana)

## YouTube direto e capas (29/12/2026, aprovado pelo Gustavo; vale acima do resto)
- O YouTube não passa mais pelo Buffer: o site envia direto. O vídeo sobe em até uma hora depois do push, fica privado e o YouTube publica na data de `quando` (até 30 dias antes). Instagram e TikTok seguem pelo Buffer, com até 9 dias de antecedência.
- Para cancelar depois do push, tirar o item da fila não basta: o vídeo já está programado no YouTube Studio e no Buffer. Avisar o Gustavo disso ao entregar o vídeo.
- Todo vídeo deitado (regularVideo) leva capa: `capas/<id>.jpg`, 1280 x 720, até 1,9 MB, e o campo `"capa": "capas/<id>.jpg"` no item do YouTube. Shorts não levam.
- Modelo aprovado: `producao/capa/capa.html` (abrir no Chrome sem tela, 1280 x 720). Robô da NOVYK à esquerda, frase de duas a quatro palavras bem grande à direita com um destaque amarelo, cena do vídeo em moldura branca, "Imagens ilustrativas" e novyk.com.br. Trocar a frase e a cena. A frase não pode prometer o que o vídeo não mostra. Canto inferior direito livre (ali fica o tempo do vídeo). Conferir também em 320 x 180.

## TikTok (28/12/2026, pedido do Gustavo: postar sozinho no YouTube, Instagram e TikTok)
- O item `-reels` de cada vídeo leva canais ["instagram","tiktok"]. Escrever também `legenda_tiktok`: uma pergunta para comentar, "novyk.com.br" por escrito (lá não há link clicável) e quatro ou cinco hashtags.
- Vídeos de curiosidade: id começando com `tk-`, formato "short", em dia sem outro vídeo no YouTube (segunda, quarta ou sábado), sempre em dois itens com o mesmo arquivo: final `-yt`, canais ["youtube"], às 11h de Fortaleza (14:00 UTC), e outro sem esse final, canais ["instagram","tiktok"], às 19h (22:00 UTC). Na descrição do Short não vai link (não é clicável): escrever "Explicação completa no site: novyk.com.br" e, na linha de baixo, "Link clicável no perfil do canal." (aprovado pelo Gustavo em 30/12/2026). Motivo: o YouTube pelo Buffer recusa vídeo com menos de 24 horas do anterior. Base em `producao/tiktok/`: `base.js` (motor), um `vN.js` por vídeo, `falas.py`, `som.py`, `t.py` (teste e render) e `junta.sh`.
- O que funcionou em canais do nicho: comparação que faz escolher um lado, título curto e grande no primeiro quadro, "no final eu mostro", legenda de poucas palavras e pergunta no fim. De 30 a 40 segundos. Não copiar visual, texto nem personagem de outro canal.
- Endereço em todos os vídeos, para todas as redes: só novyk.com.br (pedido do Gustavo em 28/12/2026). Fica escrito no alto do começo ao fim e aparece grande no fim, com a fala. A página inicial tem a faixa "Viu no vídeo?" (entre os marcadores nb-v do modelo da página inicial) com o link do artigo de cada vídeo: a cada vídeo novo, avisar o Gustavo para a faixa ser atualizada em conversa com o Chrome; manter os 4 mais recentes.

## Regras de 27/12/2026 (valem acima do resto deste guia)
- Quatro vídeos por semana: terça, quinta, sexta e domingo, às 11h de Fortaleza (14:00 UTC). Um por execução.
- O próximo vídeo é o primeiro de `roteiros/ordem.json` cujo id não aparece em `fila.json` (nem com final `-reels`).
- Cada vídeo sai em dois formatos, com a mesma narração:
  1. YouTube: deitado, 1920 x 1080, item com o mesmo id, formato "regularVideo", canais ["youtube"]. Assim os links da descrição podem ser clicados (em Shorts, não).
  2. Reels: em pé, 1080 x 1920, id com final `-reels`, formato "short", canais ["instagram"]. Na legenda não vai link: escrever "link na bio".
- Descrição do YouTube, sempre nesta ordem: duas ou três frases do assunto; "Guia completo no site: " + artigo; o texto de `bloco_links` da ordem.json, copiado sem mudar nada (Amazon, Mercado Livre e aviso de comissão); "Site: https://novyk.com.br/"; "Imagens ilustrativas e narração feitas com ajuda de inteligência artificial."; três a cinco hashtags.
- YouTube pelo Buffer: no máximo um vídeo por dia.
- Nunca trocar nem inventar link de afiliado. Não dizer preço.
- Antes do push, rodar `python3 conferir.py`: só enviar se responder ok.
- Cada vídeo precisa ser melhor que o anterior: seguir `MELHORIAS.md`.
- Deitado: `cena.py` com o sexto argumento `L` (2016 x 1134, 26 amostras) deixa os objetos à esquerda e o lado direito livre para as fichas; `edl.js` e `edlcap.py` montam. Em pé: `cena.py` sem o `L`, `ed.js` e `edcap.py`. Testar as fotos em 640 x 360 e olhar uma folha de quadros antes do render final.
- Nenhuma ficha pode cobrir a parte do objeto de que a fala trata.

## Regras (valem sempre)
- Fatos só do roteiro em `roteiros/`. Não inventar número, teste, opinião, preço ou resultado. Nada de caso de atendimento.
- Aparelhos genéricos: sem marca, logotipo nem cópia do desenho de um produto real. Apresentador: o robô da NOVYK que já está em `producao/film_v.js`.
- Selo "Animação ilustrativa" na tela o tempo todo. Na descrição: "Animação ilustrativa, feita com ajuda de inteligência artificial."
- Nada pisca mais de 3 vezes por segundo. Trilha original. Nunca colocar senha, chave ou dado pessoal aqui: o repositório é público.
- Português do Brasil.

## Estilo padrão: estúdio (aprovado pelo Gustavo em 27/12/2026: "vamos usar assim"; base em `producao/estudio/`)
- `robo.js` e `robo.py`: robô da NOVYK como apresentador, com prateleiras e microfone. Tela cheia (1920 x 1080) na abertura e em um trecho de aviso; janela no canto (480 x 480) no resto. A boca segue `dur.json`.
- `cena2.py`: fotos em cenário claro de casa (mesa de madeira, planta, teclado, livros, janela). 1760 x 990, 24 amostras, final `L`. Sufixo `_m` faz plano de detalhe. De 6 a 8 fotos por vídeo, com objetos do assunto.
- `est.js` e `estcap.py`: moldura, título grande, etiquetas presas ao aparelho, barras de comparação, legenda embaixo. Corte a cada 2 a 4 segundos, no tempo da fala (lista `C`).
- `musica.py`: trilha original com instrumentos (`pip install --no-deps tinysoundfont`). Mudar acordes, andamento e melodia a cada vídeo. `efeitos.py`: som leve nos cortes e nas etiquetas.
- Para o Reels, adaptar a montagem para 1080 x 1920 com o mesmo estilo.

## Estilo de referência (pedido do Gustavo em 27/12/2026, à noite)
Ele gosta do estilo dos canais de lista e comparativo de celular: aparelho em cenário de casa, um produto por vez, ritmo rápido. O que seguir:
- Cenários claros e variados (mesa de madeira com teclado e planta, poltrona, parede colorida, janela), e não só o fundo escuro. Trocar de plano a cada 3 ou 4 segundos: aberto, detalhe, de lado.
- Etiqueta pequena com o nome do produto no canto de baixo, à direita, enquanto se fala dele. Com aparelho genérico na imagem, manter o selo "Imagens ilustrativas".
- Vídeo do YouTube dividido por produto ou por pergunta, com um "para quem é" e um "para quem não é" em cada parte. Pode passar de 1 minuto quando houver fatos no roteiro.
- Se existir gravação própria do Gustavo em `filmagens/<id>/`, usar no lugar das imagens geradas.
- Nunca usar trecho ou foto de outro canal, nem imagem de fabricante ou loja sem autorização escrita ou regra publicada que permita. Estar no site oficial não libera o uso. Não copiar roteiro, título, capa ou marca de outro canal.

## Estilo visual (pedido do Gustavo em 27/12/2026): realista
- Padrão: imagem com cara de foto de estúdio, como em unboxing e comparativo. Base em `producao/realista/`: `cena.py` (Blender, `pip install bpy`, motor Cycles) gera as fotos, uma por cena; `ed.js` e `edcap.py` fazem movimento, fichas, legenda e montagem; `voz.py` e `som.py` como antes.
- Renderizar de 5 a 7 fotos em 1188 x 2112 com 28 amostras (cerca de 3 minutos cada, em segundo plano) e testar antes em 540 x 960 com 12 amostras. Objeto que se mexe (tampa, peça) sai em foto separada com fundo transparente.
- Selo "Imagens ilustrativas" no lugar de "Animação ilustrativa". Aparelhos sempre genéricos. O nome do modelo só aparece em texto, com dados da ficha oficial, e o vídeo diz que não testamos.
- Nunca apresentar como unboxing real, teste ou opinião de uso.
- O robô continua como opção em vídeos de tira-dúvida.

## Passo a passo
1. Clonar o repositório e ler `fila.json`. O próximo vídeo é o primeiro roteiro de `roteiros/` cujo id ainda não está na fila.
2. Ferramentas: `pip install kokoro-onnx soundfile scipy pillow`; `npm i three@0.188 esbuild`; modelos de voz `kokoro-v1.0.onnx` e `voices-v1.0.bin` em github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/. Fonte Poppins do sistema. Trabalhar fora do repositório e copiar no fim.
3. `falas.json`: 8 a 10 falas `[texto da legenda, texto para a voz]`. Na voz, escrever como se fala: Wi-Fi = "uai fai", TV = "tevê", novyk.com.br = "nóvic, ponto com, ponto bê érre". Rodar `voz.py` (voz pf_dora) e `som.py` (trilha, mixagem e `legenda.srt`; o número de falas e a pausa do fim estão fixos em 10 falas).
4. Cena: partir de `film_v.js` (1080 x 1920, 30 quadros). Manter materiais, luz, robô, cartões, legenda na tela e tempos vindos de `dur.json`; criar objetos e cenas próprios do assunto. `cues.json` sai da legenda. Montar com esbuild em `out_v.js`.
5. Conferir quadros com `capv.py` (um por cena, em folha única) e corrigir antes do render: nada cortado, coberto ou ilegível; título até y 400 e legenda perto de y 1500.
6. Render com `rendv.py`, em dois processos em segundo plano (cerca de 12 a 15 minutos). Juntar com concat, áudio com `loudnorm=I=-14:TP=-1.5`. Conferir duração de 40 a 90 segundos, 1080x1920, áudio presente e uma folha de quadros do arquivo final.
7. Salvar em `videos/<id>.mp4` (menos de 90 MB) e os arquivos da cena em `producao/<id>/`.
8. Acrescentar em `fila.json`, sem mexer nos itens antigos: id, arquivo, formato "short", titulo (até 90 caracteres), descricao (com o link do artigo), legenda_reels, capa_ms, canais ["youtube","instagram"], quando (UTC). Validar o JSON, fazer commit e push na main.

O site lê a fila de hora em hora e manda ao Buffer o que vence nas próximas 24 horas. Situação: WordPress, Fila do Instagram, Vídeos.
Para cancelar um vídeo antes de sair, tirar o item da fila mais de 24 horas antes da data.

## Imagens reais (pedido do Gustavo em 30/12/2026)
- Preferir fotos reais do aparelho: fotos do próprio Gustavo ou fotos com licença livre para uso comercial (CC0, CC BY), com autor e licença na descrição. Conferir se a foto é do modelo certo. A regra sobre imagem de fabricante, loja ou outro canal continua valendo.
- **Padrão de todos os vídeos em pé a partir de 30/12/2026** (o Gustavo pediu "fotos reais em momentos curtos, bem profissional"): alternar foto real e 3D, cada foto de 1 a 2 segundos, de 5 a 8 fotos por vídeo, com aproximação lenta e corte com clarão curto. O 3D fica para o que não tem foto livre, para comparar e para o robô no fim. Modelo: `producao/tiktok/w5.js` (função `corte`) e fotos em `w5-foto/`.
- Fontes: Pexels (uso comercial livre, sem crédito obrigatório) e Wikimedia só com CC0, domínio público ou CC BY (crédito na tela e na descrição). Não usar CC BY-SA. A foto precisa ser do objeto certo; se mostrar outro modelo, não usar.
- As fotos são capturadas pela tela do Chrome do Gustavo, em partes, e montadas; a sessão na nuvem não baixa desses sites. Tarefa sem Chrome: usar só 3D ou fotos já guardadas no projeto.
- **Todo vídeo de curiosidade precisa ter um artigo no site** (pedido do Gustavo em 30/12/2026). Antes de produzir, procurar no blog; se não existir, avisar o Gustavo e criar o artigo antes de o vídeo sair, com fontes. Os números do vídeo saem do artigo. O vídeo vai sempre para YouTube, Instagram e TikTok.
- Como refazer um vídeo antigo com fotos: definir `window.CUTS` no começo do `vN.js`/`wN.js` (por cena: [segundo, foto ou 0 para o 3D, centro x, centro y, zoom inicial, zoom final, etiqueta]); `base.js` desenha as fotos e esconde as etiquetas presas ao 3D. Fotos já guardadas em `producao/tiktok/fotos/` (nome = número no Pexels) podem ser reaproveitadas. Vídeo refeito leva id novo com `-r2`.
