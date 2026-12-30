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

## O que o código trata

- Validação de entrada: ID repetido, número inválido e vírgula decimal.
- Remoção de peça com confirmação e reorganização das caixas.
- Critérios definidos como constantes, alterados em um só lugar.

Os dados ficam em memória e se perdem ao fechar. O próximo passo seria salvar em arquivo ou banco de dados.

Projeto da disciplina de Algoritmos e Lógica de Programação (UniFECAF).
