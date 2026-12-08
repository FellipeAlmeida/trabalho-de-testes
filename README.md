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
# trabalho-de-testes
