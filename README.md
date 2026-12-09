# T4-IA

Integrantes

- Henrique Carvalho e Silva (2410365)
- João Miguel Rodrigues Montenegro (2411289)

Modúlos

1) Memory.py

    * Armazena todo o conhecimento e as observações adquiridas pelo bot durante a partida.
    * Cada observação é separada em 3 tipos diferentes: memória local, adjacente e volátil
    * A memória local representa as observações adquiridas somente quando o bot está fisicamente em um tile. (Ex: luz azul)
    * A memória adjacente representa as observações que podem ser adquiridas estando adjacentes a um tile. (Ex: brisa)
    * A memória volátil representa as observações que podem mudar com o tempo e devem ser esquecidas após um certo tempo. 
      No nosso caso, 10 ações. (Ex: Passos, Visão de um inimigo)
    * Para guardar essas informações, utilizamos da classe 'Tile', que possui uma posição, um identificador de certeza da observação
    e duas listas: observações e volatil.
    * As 3 memórias são resetadas entre as partidas.

