# Trabalho de Testes e Qualidade de Software

---

## TDD - Test Driven Development

### Rodada 1 -

Teste de "Compras abaixo de R$ 100: sem desconto" da atividade, deu erro pq não adicionei essa funcionalidade ainda.

![alt text](images/image.png)

**Estado do teste antes da implementação da função.**

![alt text](images/image-1.png)

**Estado da função**

![alt text](images/image-2.png)

**Estado da função após implementação**

![alt text](images/image-3.png)

**Novo resultado**

![alt text](images/image-4.png)

---

### Rodada 2 -

**Estado do teste**

![alt text](images/image-5.png)

**Estado da função**

![alt text](images/image-6.png)

**Resultado**

![alt text](images/image-7.png)

**Implementação**

![alt text](images/image-8.png)

**Novo resultado**

![alt text](images/image-9.png)

---

### Rodada 3 -

**Teste**

![alt text](images/image-21.png)

**Função**

![alt text](images/image-22.png)

**Resultado**

![alt text](images/image-12.png)

**Implementação**

![alt text](images/image-13.png)

**Resultado final**

![alt text](images/image-14.png)

---

### Rodada 4 -

**Teste**

![alt text](images/image-15.png)

**Função**

![alt text](images/image-16.png)

**Resultado**

![alt text](images/image-17.png)

**Implementação**

![alt text](images/image-18.png)

**Resultado Final**

![alt text](images/image-24.png)

**Refatoração da função**

![alt text](images/image-23.png)

---

## Testes de Segurança

![alt text](images/image-20.png)

---

## Testes de Desempenho Backend

### a) Em qual ponto o sistema começa a apresentar indícios de saturação?

Os primeiros sinais aparecem com 100 usuários simultâneos: a latência p95 sobe de 150 para 420 ms, surgem erros (1%) e a vazão deixa de crescer na mesma proporção. Com 200 usuários a saturação é clara: a vazão estagna em 710 req/s, a latência chega a 1.800 ms e os erros a 15%.

### b) Por que a vazão diminui com 500 usuários?

Porque o sistema está sobrecarregado. Provavelmente recursos como CPU, memória, threads ou conexões com o banco de dados se esgotaram. As requisições se acumulam em filas, estouram o tempo limite e falham (65% de erros). O servidor gasta recursos com requisições que não são concluídas e passa a entregar menos.

### c) Quais possíveis melhorias poderiam ser realizadas?

- Monitorar CPU, memória e banco de dados para localizar o gargalo.
- Usar cache (por exemplo, Redis) para conteúdos muito acessados.
- Escalar horizontalmente.
- Processar tarefas demoradas em filas assíncronas.
- Aplicar limite de requisições, timeouts e circuit breaker.
- Repetir o teste de carga após as mudanças.

---

## Testes de Desempenho Frontend

### d) Classifique as métricas de desempenho no Mobile.

| Métrica     | Resultado | Classificação | Faixa considerada boa |
| ----------- | --------- | ------------- | --------------------- |
| Performance | 42        | Ruim          | 90 a 100              |
| LCP         | 5,2 s     | Ruim          | até 2,5 s             |
| INP         | 650 ms    | Ruim          | até 200 ms            |
| CLS         | 0,32      | Ruim          | até 0,1               |

### e) Explique como cada métrica prejudica a experiência do usuário.

- **Performance (42):** é uma nota geral de laboratório e indica que a página é lenta no celular, o que aumenta o risco de abandono.
- **LCP (5,2 s):** o conteúdo principal demora a aparecer, e o usuário pode achar que a página travou e desistir.
- **INP (650 ms):** a página demora a responder a toques e cliques, o que pode levar a cliques repetidos, como ao adicionar um produto ao carrinho.
- **CLS (0,32):** os elementos mudam de lugar durante o uso, fazendo o usuário perder a leitura ou clicar no botão errado.

### f) Utilize o Lighthouse em um site real de comércio eletrônico e compare os resultados com os apresentados.

Foi analisada a versão mobile da Amazon (amazon.com) no PageSpeed Insights:

![Resultado da Amazon no PageSpeed Insights](images/image-21.png)

| Indicador (Mobile) | Exercício     | Amazon                | Comparação          |
| ------------------ | ------------- | --------------------- | ------------------- |
| Performance        | 42 (ruim)     | 56 (precisa melhorar) | Amazon melhor       |
| LCP                | 5,2 s (ruim)  | 10,9 s (ruim)         | Amazon pior         |
| CLS                | 0,32 (ruim)   | 0 (bom)               | Amazon muito melhor |
| INP                | 650 ms (ruim) | não aparece no print  | Não comparável      |

A Amazon teve nota geral superior à do sistema do exercício, 56 contra 42, e ótima estabilidade visual (CLS 0). Porém, seu LCP foi bem pior: o maior conteúdo da tela levou 10,9 s para aparecer.

O teste também mostrou FCP de 3,6 s (ruim) e TBT de 260 ms (precisa melhorar). O TBT indica bloqueios que podem atrasar a resposta da página, mas não substitui o INP.

Como melhorias, recomenda-se otimizar e priorizar as imagens principais, reduzir os recursos que bloqueiam a renderização e adiar o JavaScript não essencial.

> _Observação: os valores da Amazon são de laboratório (simulação do Lighthouse), enquanto LCP, INP e CLS do exercício são dados de campo (usuários reais). Por isso, a comparação é apenas aproximada._

---

## Decisão Final

- [ ] Regras de negócio implementadas e testadas
- [ ] Autenticação funcionando corretamente
- [ ] Controle de acesso aos recursos
- [ ] Desempenho adequado no back-end
- [ ] Desempenho adequado no front-end

**Decisão:** ☐ Aprovado ☐ Aprovado com ressalvas ☒ Reprovado

**Justificativa e problemas prioritários:** o sistema não deve ir para produção, pois satura sob carga, chegando a 65% de erros com 500 usuários, e todas as métricas no Mobile são ruins. As prioridades são eliminar o gargalo do back-end, melhorar LCP, INP e CLS no celular e repetir os testes antes da Black Friday.
