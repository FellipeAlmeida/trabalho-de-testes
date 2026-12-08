# Trabalho de Testes e Qualidade de Software

## TDD - Test Driven Development

### Rodada 1 -

Teste de "Compras abaixo de R$ 100: sem desconto" da atividade, deu erro pq não adicionei essa funcionalidade ainda.

![alt text](image.png)

Estado do teste antes da implementação da função.

![alt text](image-1.png)

Estado da função

![alt text](image-2.png)

Estado da função após refatoração

![alt text](image-3.png)

Novo resultado
![alt text](image-4.png)

### Rodada 2 -

Estado do teste
![alt text](image-5.png)

Estado da função
![alt text](image-6.png)

Resultado
![alt text](image-7.png)

Refatoração
![alt text](image-8.png)

Novo resultado
![alt text](image-9.png)

### Rodada 3 -

Teste
![alt text](image-10.png)

Função
![alt text](image-11.png)

Resultado
![alt text](image-12.png)

Refatoração
![alt text](image-13.png)

Resultado final
![alt text](image-14.png)

### Rodada 4 -

Teste
![alt text](image-15.png)

Função
![alt text](image-16.png)

Resultado
![alt text](image-17.png)

Refatoração
![alt text](image-18.png)

Resultado Final
![alt text](image-19.png)

## Testes de Segurança

![alt text](image-20.png)

## Testes de Desempenho Backend

a) Em qual ponto o sistema começa a apresentar indícios de saturação?

Os primeiros sinais aparecem com 100 usuários simultâneos: a latência p95 sobe de 150 para 420 ms, surgem erros (1%) e a vazão deixa de crescer na mesma proporção. Com 200 usuários a saturação é clara: a vazão estagna em 710 req/s, a latência chega a 1.800 ms e os erros a 15%.

b) Por que a vazão diminui com 500 usuários?

Porque o sistema está sobrecarregado. Provavelmente recursos como CPU, memória, threads ou conexões com o banco de dados se esgotaram. As requisições se acumulam em filas, estouram o tempo limite e falham (65% de erros). O servidor gasta recursos com requisições que não são concluídas e passa a entregar menos.

c) Quais possíveis melhorias poderiam ser realizadas?

Monitorar CPU, memória e banco de dados para localizar o gargalo.
Usar cache (por exemplo, Redis) para conteúdos muito acessados.
Escalar horizontalmente.
Processar tarefas demoradas em filas assíncronas.
Aplicar limite de requisições, timeouts e circuit breaker.
Repetir o teste de carga após as mudanças.

## Testes de Desempenho Frontend

**f) Utilize o Lighthouse em um site real e compare os resultados com os apresentados.**

Foi analisada a versão mobile do YouTube no PageSpeed Insights:

| Indicador (Mobile) | Exercício     | YouTube               | Comparação           |
| ------------------ | ------------- | --------------------- | -------------------- |
| Performance        | 42 (ruim)     | 61 (precisa melhorar) | YouTube melhor       |
| LCP                | 5,2 s (ruim)  | 8,9 s (ruim)          | YouTube pior         |
| CLS                | 0,32 (ruim)   | 0,001 (bom)           | YouTube muito melhor |
| INP                | 650 ms (ruim) | não aparece no print  | Não comparável       |

O YouTube teve desempenho geral superior ao do sistema do exercício, com nota 61 contra 42, e excelente estabilidade visual (CLS de 0,001). Porém, seu LCP foi pior: o maior conteúdo da tela levou 8,9 s para aparecer, o que passa a sensação de lentidão.

O teste também mostrou FCP de 2,7 s, Speed Index de 4,0 s e TBT de 370 ms, todos na faixa que precisa melhorar. O TBT indica bloqueios que podem atrasar a resposta da página, mas não substitui o INP.

Como melhorias, recomenda-se priorizar o carregamento do conteúdo principal, reduzir e adiar o JavaScript não essencial e dividir tarefas longas.

_Observação: os valores do print são de laboratório (simulação do Lighthouse), enquanto LCP, INP e CLS do exercício são dados de campo (usuários reais). Por isso, a comparação é apenas aproximada._

**Atenção antes de entregar:** a questão pede um site de **comércio eletrônico**, e o YouTube é uma plataforma de vídeos. Para não perder ponto, teste uma loja como Mercado Livre, Amazon ou Magazine Luiza e me mande o print, que eu adapto a resposta.
