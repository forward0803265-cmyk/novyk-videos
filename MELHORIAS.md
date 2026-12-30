# Um vídeo melhor que o outro

Como usar: antes de produzir, escolher a primeira melhoria ainda sem marca e aplicar no vídeo da vez, sem perder as anteriores. Depois, marcar e anotar em uma linha o que funcionou e o que ficou ruim. Se não der para fazer direito, deixar sem marca e passar para a seguinte.

## Sempre
- Gancho nos 3 primeiros segundos: a dúvida e o que a pessoa ganha.
- Cenário e objetos próprios do assunto. Não repetir as fotos do vídeo anterior.
- Folha de quadros conferida: nada cortado, coberto ou ilegível.

## Lista
- [x] 006: fotos realistas, abertura da caixa, ficha lado a lado, versão deitada para o YouTube.
- [x] 006 v2: apresentador, moldura, etiquetas, música com instrumentos e efeitos nos cortes.
- [x] Cenário claro de casa (mesa com teclado e planta, poltrona, parede colorida), troca de plano a cada 3 ou 4 segundos e etiqueta com o nome do produto.
- [x] 007: Fundo desfocado de verdade (profundidade de campo) e poeira ou marcas leves nas superfícies.
- [x] 008: Sons leves combinando com a cena: caixa abrindo, clique do cabo, toque na mesa.
- [x] 008: Um trecho com câmera em movimento de verdade (2 a 3 segundos renderizados quadro a quadro, em tamanho menor e ampliado).
- [ ] Ritmo: nenhuma imagem parada por mais de 4 segundos; usar detalhe e plano aberto da mesma cena.
- [x] 007: Capítulos na descrição do YouTube, quando o vídeo passar de 1 minuto (primeiro em 0:00, pelo menos três, de 10 segundos ou mais).
- [x] 008: Cenário completo: quarto, sala ou mesa de trabalho, com luz de janela.
- [ ] Vídeo do YouTube mais longo (2 a 3 minutos), com um exemplo a mais; o Reels continua curto.
- [x] 007: Resumo final em uma tela, bom para a pessoa tirar print.
- [ ] Tela do aparelho com animação própria (rolagem, carga subindo).
- [ ] Rever os 10 vídeos anteriores e corrigir o que se repete demais.

## Notas
- 007: `cena7.py` faz notebook, tablet, caneta, caneca e sofá, com desfoque de lente (f de 0,3 a 0,55, porque a cena é 10 vezes maior) e marcas de dedo e poeira. `est7.js` monta os dois formatos no mesmo arquivo (`est7.py L` ou `V`). Fotos próprias para o vídeo em pé: cerca de 2,5 minutos cada. Ruim: na primeira versão a mesa parecia chão, os cartões cobriam o rosto do robô no vídeo em pé e as fichas cobriam a tela; corrigido.
- 008: `cena8.py` monta uma sala inteira em metros (piso de tábuas, sofá, rack, cortina, janela) e muda a luz: `dia`, `tarde` e `noite` usam a mesma câmera, então uma foto vira a outra na montagem (`funde` e `vira` em `est8.js`). Fotos em 24 amostras: 2 a 2,5 minutos cada. Câmera andando: `MOV=36 python3 cena8.py pasta 1280 720 12 dia L` (30 segundos por quadro), depois ampliado para 30 quadros por segundo no `rend.sh`. Sons da cena feitos em `efeitos.py` (controle, cortina, peça na mesa, TV ligando). Ruim: a voz lia "ô léd" como "ó circunflexo"; escrever "oléd", "quê léd" e "míni léd". Reflexo da janela deixava o preto do OLED cinza; corrigido olhando a tela de frente. Conferir a leitura com `Tokenizer().phonemize` do kokoro.
