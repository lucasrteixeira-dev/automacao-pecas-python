# Inspeção de qualidade de peças (Python)

Programa de terminal que aprova ou reprova peças de uma linha de montagem, organiza as aprovadas em caixas e gera um relatório. Usa só a biblioteca padrão.

## Regras

| Critério | Aprovação |
|---|---|
| Peso | 95 g a 105 g |
| Cor | azul ou verde (aceita maiúsculas e acentos) |
| Comprimento | 10 cm a 20 cm |

A peça precisa cumprir os três. Quando reprova, todos os motivos são registrados. Cada caixa fecha com 10 peças.

## Como rodar

Requer Python 3.8 ou superior.

```bash
git clone https://github.com/lucasrteixeira-dev/automacao-pecas-python.git
cd automacao-pecas-python
python main.py
```

A opção 6 do menu carrega 12 peças de exemplo.

## Exemplo de relatório

Trecho da opção 5 depois de carregar os exemplos:

```text
Total de peças cadastradas : 12
Total de peças aprovadas   : 8
Total de peças reprovadas  : 4
Taxa de aprovação          : 66,7%

--- Motivos de reprovação ---
  2x Peso fora da faixa (95g a 105g)
  2x Cor inválida (aceitas: azul ou verde)
  2x Comprimento fora da faixa (10cm a 20cm)
  (uma peça pode ter mais de um motivo)

--- Caixas ---
Caixas fechadas            : 0
Peças na caixa em aberto   : 8
Total de caixas utilizadas : 1
```

## Testes

```bash
python -m unittest
```

Cobrem os limites de peso e comprimento e a leitura de números.

## O que o código trata

- Validação de entrada: ID repetido, número inválido e vírgula decimal.
- Remoção de peça com confirmação e reorganização das caixas.
- Critérios definidos como constantes, alterados em um só lugar.

Os dados ficam em memória e se perdem ao fechar. O próximo passo seria salvar em arquivo ou banco de dados.

Projeto da disciplina de Algoritmos e Lógica de Programação (UniFECAF).
