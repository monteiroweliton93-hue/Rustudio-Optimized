# Rustudio Optimizer Toolkit

Ferramentas de diagnóstico e comparação de desempenho para investigar inicialização,
carregamento de projetos, renderização e execução no Rustudio.

> **Estado honesto:** este pacote ainda não altera o código-fonte nem substitui o APK.
> Ele fornece análise reproduzível para localizar gargalos antes de aplicar patches.
> Não existe ganho de velocidade garantido sem capturas reais e testes A/B.

## Por que começar assim?

O repositório oficial do Rustudio já inclui MicroProfiler, capturas `.rsprof`,
relatórios JSON e comparação entre duas capturas. O primeiro início também baixa
conteúdo integrado do Roblox (aproximadamente 60 MB, conforme o README upstream).
O objetivo é separar o custo de primeira execução do custo normal de inicialização.

## Conteúdo

- `scripts/analyze_report.py`: classifica os maiores custos de um relatório JSON.
- `scripts/compare_profiles.sh`: gera relatório e diff de duas capturas.
- `docs/ANDROID.md`: procedimento para medir no Android.
- `docs/OPTIMIZATION_PLAN.md`: ordem recomendada de investigação e critérios para patches.

## Requisitos

- Python 3.9+ (somente biblioteca padrão) para análise JSON.
- Binário Rustudio com suporte aos comandos de profiling para usar `compare_profiles.sh`.
- Para capturar no Android, use o MicroProfiler do próprio Rustudio e exporte os arquivos.

## Uso do analisador

```bash
python scripts/analyze_report.py profile-report.json --top 20
```

O arquivo de entrada deve ser produzido pelo Rustudio com `--profile-report arquivo.rsprof --json`
ou exportado em formato JSON compatível.

## Comparar duas capturas

```bash
bash scripts/compare_profiles.sh /caminho/para/rustudio antes.rsprof depois.rsprof
```

O script não cria a captura: ele compara arquivos que você já gravou.

## Licença e créditos

Este toolkit é uma ferramenta independente de diagnóstico. Rustudio é um projeto separado.
Consulte a licença e os avisos de copyright do repositório upstream antes de incorporar
qualquer código ou distribuir um fork. Este pacote não inclui código proprietário da Roblox.
