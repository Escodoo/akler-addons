Este módulo altera, apenas para a empresa Akler, como a base de cálculo do
IRPJ RET (IRRF) é calculada no ``l10n_br_fiscal``: o desconto incondicional
deixa de ser subtraído da base do IRPJ RET, de forma que a retenção passa a
incidir sobre o valor total faturado, em vez do valor líquido (já descontado).

O comportamento é controlado por um campo booleano na empresa (Contabilidade >
Fiscal > Taxes > IRPJ), desligado por padrão e feito para ser ativado
manualmente apenas na empresa Akler.
