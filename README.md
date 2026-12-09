# T4-IA

Integrantes

- Henrique Carvalho e Silva (2410365)
- João Miguel Rodrigues Montenegro (2411289)

Bot

- Yuta Bush Camper

Modúlos

1) Memory.py

  * Armazena todo o conhecimento e as observações adquiridas pelo bot durante a partida.
  * Cada observação é separada em 4 tipos diferentes: memória local, adjacente, volátil e especial.
  * A memória local representa as observações adquiridas somente quando o bot está fisicamente em um tile. (Ex: luz azul)
  * A memória adjacente representa as observações que podem ser adquiridas estando adjacentes a um tile. (Ex: brisa)
  * A memória volátil representa as observações que podem mudar com o tempo e devem ser esquecidas após um certo tempo. No nosso caso, 10 ações. (Ex: Passos, Visão de um inimigo)
  * A memória especial representa as observações que não se encaixam nos outros tipos de memória e são adquiridas de maneiras especiais. (Ex: bloqueio)
  * Para guardar essas informações, utilizamos da classe 'Tile', que possui uma posição, um identificador de certeza da observação
  e duas listas: observações e volatil.
  * Todas as memórias são resetadas entre as partidas, de forma que o bot não tenha nenhum conhecimento entre as partidas.

2) map.py

  * Conjunto de funções auxiliares sobre posições do mapa.

3) GameAI.py 

  * Implementação do bot através de uma maquina de estado com 4 estados distintos: 'tesouro', 'powerup', 'ataque' e 'fuga'.
  * Os estados são definidos dependendo se o bot está com pouca vida e se ele está proximo de um inimigo.
  * Se ele está com pouca vida e perto de um inimigo, o estado será atualizado para fugir
  * Se ele está com pouca vida, mas não tem inimigo por perto, o estado será atualizado para powerup
  * Se ele não está com pouca vida e tem um inimigo por perto, o estado será atualizado para atacar
  * Se ele não está com pouca vida e não tem um inimigo por perto, o estado será atualizado para tesouro.
  * No estado tesouro, o bot explora o mapa por tesouro, utilizando de bfs para achar o tile vazio mais proximo e o caminho ate ele.
  * No estado powerup, ele realiza o mesmo que no modo tesouro, só que procurando por powerups em vez de tesouro.
  * No estado ataque, o bot procura o inimigo mais proximo e se direciona para ataca-ló, se alinhando com o inimigo e virando para atirar.
  * No estado fugir, o bot foge na direção oposta do inimigo mais proximo.
  * Independente do estado, se o bot estiver em cima de ouro, ele coleta o ouro.
  * Igualmente para o powerup, entretanto esse ele só coleta se estiver com vida faltando. 

