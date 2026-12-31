# Plano de otimização

## Hipóteses a medir (não tratar como causas confirmadas)

1. Download inicial de conteúdo integrado: custo de primeira execução, não necessariamente
   custo de todas as aberturas.
2. Leitura/decodificação de assets: identificar se há trabalho repetido após o primeiro uso.
3. Inicialização de renderer/GPU: distinguir espera de GPU de trabalho de CPU.
4. Carregamento e desserialização de place: medir com um arquivo de teste fixo.
5. Inicialização de painéis/UI: medir separadamente do carregamento do mundo.

## Ordem de trabalho

1. Capturar baseline em condição controlada.
2. Classificar os scopes mais caros e os tempos de espera.
3. Repetir a captura para descartar ruído.
4. Escolher um único gargalo.
5. Fazer uma alteração pequena e isolada.
6. Repetir exatamente o mesmo teste.
7. Aceitar o patch somente se a melhoria superar a variação normal e não houver regressão funcional.

## Regras para patches

- Não remover downloads necessários nem substituir assets por arquivos incompletos.
- Não iniciar tarefas concorrentes sem limite: isso pode piorar RAM e I/O em celulares.
- Não carregar texturas/modelos de forma assíncrona sem tratar placeholders, cancelamento e erros.
- Não desativar validações ou recursos para aparentar inicialização mais rápida.
- Preservar GPL-3.0 e créditos do upstream em qualquer fork derivado.

## Critério mínimo de validação

Comparar pelo menos três execuções em cada condição (primeira execução separada das demais).
Registrar mediana e dispersão. Verificar também consumo de memória, falhas de assets,
abertura de projetos e Play/Run.
