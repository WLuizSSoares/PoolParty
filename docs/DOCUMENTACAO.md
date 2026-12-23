#  Objetivo geral
Desenvolver um sistema de gerenciamento de locações de casas e espaços de lazer que centralize o controle de reservas, clientes, pagamentos e despesas, proporcionando maior organização operacional, acompanhamento financeiro e facilidade de acesso às informações necessárias para a administração do negócio.
#  Objetivos específicos
•	Permitir o cadastro e o gerenciamento dos espaços disponíveis para locação, incluindo suas capacidades, modalidades e valores de tabela.
•	Organizar os dados dos clientes, mantendo informações de contato e observações relevantes para o atendimento.
•	Registrar, editar, cancelar e acompanhar reservas, considerando as particularidades de cada espaço e modalidade de locação.
•	Controlar a disponibilidade dos espaços por meio de um calendário, impedindo a sobreposição de reservas em uma mesma casa.
•	Registrar pagamentos e calcular automaticamente os valores restantes a receber de cada reserva.
•	Diferenciar reservas pendentes, confirmadas, canceladas e cortesias, evitando inconsistências no controle financeiro.
•	Permitir o registro de despesas relacionadas à manutenção e ao funcionamento dos espaços.
•	Apresentar indicadores financeiros que auxiliem na análise das entradas, despesas e resultados por período e por espaço.
•	Disponibilizar uma interface adaptada para dispositivos móveis e permitir a consulta ao calendário mesmo sem conexão com a internet.
•	Implementar mecanismos de autenticação, proteção de dados e backup para preservar a segurança e a integridade das informações.

# Requisitos funcionais
 ID   |	Requisito |	Fase |
|:--- | :--- | :---: | 
 RF-01|	Cadastrar, editar e desativar casas (nome, capacidade, modalidades e valores de tabela) |	MVP
 RF-02| Cadastrar e editar clientes, com validação de nome e telefone |	MVP
 RF-03|	Criar reserva escolhendo casa, cliente, data e modalidade (início e fim preenchidos automaticamente) |	MVP
 RF-04|	Bloquear reservas com horários sobrepostos na mesma casa |	MVP
 RF-05|	Exibir calendário de ocupação |	MVP
 RF-06|	Editar e cancelar reserva (decisão do dono) |	MVP
 RF-07|	Registrar valor final diferente da tabela, com motivo |	MVP
 RF-08|	Registrar pagamento ou estorno (valor, data, forma: Pix ou dinheiro) |	MVP
 RF-09|	Calcular o saldo restante de cada reserva |	MVP
 RF-10|	Marcar reserva como cortesia ou sinal dispensado |	MVP
 RF-11|	Remarcar reserva transferindo o sinal para a nova data |	Fase 2
 RF-12|	Listar quem deve, com valor e data de entrada |	Fase 2
 RF-13| Registrar despesas (categoria, valor, data, casa opcional) |	Fase 2
 RF-14|	Dashboard: entradas, despesas, lucro por período e por casa |	Fase 2
 RF-15|	Registrar reserva offline e sincronizar depois |	Fase 3
 RF-16|	Histórico por cliente (reservas e observações) |	Fase 3

# Requisitos não funcionais
ID | Requisito |
| :-- | :--: |
RNF-01 |	Interface pensada para iPhone: botões grandes, fonte legível
RNF-02 |	Registrar uma reserva em menos de 1 minuto
RNF-03 |	Instalável na tela inicial (PWA)
RNF-04 |	Calendário disponível offline (leitura)
RNF-05 |	Login obrigatório; dados nunca expostos sem autenticação
RNF-06 |	Backup automático no servidor; nenhuma perda de dados
RNF-07 |	Tratamento de dados pessoais conforme a LGPD (mínimo necessário, possibilidade de apagar cliente)
RNF-08 | 	Casas cadastráveis, sem limite fixo no código (a 3ª casa entra sem mexer no sistema)

# 7. Regras de negócio

ID |	Regra |
| :-- | :--: |
RN-01 |	Reservas da mesma casa não podem ter horários sobrepostos (encostar não conflita)
RN-02 | Espaço 1: apenas 8h–22h
RN-03 |	Espaço 2: diurno (8h–22h), noturno (22h–amanhecer) ou dia+noite (8h–amanhecer, chave antes das 8h)
RN-04 |	Valor de tabela por casa e modalidade; o dono pode alterar o valor final
RN-05 |	Sinal = 50% do valor final, pago ao reservar; os outros 50%, na entrada
RN-06 |	Sem sinal, a reserva fica “pendente”, salvo sinal dispensado
RN-07 |	Cancelamento não devolve o sinal; devolução só por decisão do dono
RN-08 |	Remarcação transfere o sinal à nova reserva
RN-09 |	Limpeza feita por funcionários da empresa não é despesa do sistema; limpeza avulsa é

Status de reserva: pendente -> confirmada -> concluída; ou cancelada; ou remarcada.
Cortesia é uma confirmada com valor final R$0.

# 8. Decisões
Estas definem o modelo de dados. 
1.	Fim do “amanhecer”: O fim do período noturno é configurável por modalidade. O valor padrão é 6h.
2.	Desconto do dia seguinte: guardar só o valor final e o motivo, sem regra automática. O sistema sugere, o proprietário decide. Decidido
3.	Valor noturno do Espaço 2: cadastrar R$600 como tabela, editável. Decidido
4.	Horário de entrada e saída nas modalidades noturnas: cada modalidade ter início e fim próprios, cadastrados na casa. Decidido
5.	Prazo de segurar data sem sinal: não vira regra no MVP. Fica o status pendente e o proprietário resolve. Decidido
6.	Consultar calendário UC-04: Visão de mês inteiro. A visão geral exibe as reservas de todas as casas no mesmo calendário, cada uma identificada pela casa e pelo status; o filtro seleciona uma única casa. Em telas pequenas, cada dia mostra marcadores resumidos, e os cartões com os detalhes da reserva abrem ao tocar no dia.
7.	Registrar pagamento UC-07:

# 9. Escopo e MVP
A priorização seguiu o método MoSCow: “se isso não existir, o problema principal continua resolvido?”

Categoria |	Itens (proposta inicial)
| :-- | :--: |
Must (sem isso não serve) |	Casas, clientes (validados), reserva com modalidade, bloqueio de conflito, calendário (geral e por casa), login, pagamentos e saldo (MVP)
Should(logo depois) |	Remarcação, devedores (Fase 2)
Could(se sobrar tempo) |	Despesas, dashboard, histórico do cliente, offline de escrita (Fases 2 e 3)
Won’t(por enquanto) |	Estoque de cadeiras e mesas, app nativo, Pix integrado, aviso automático por WhatsApp, vários perfis de usuário, multiempresa

# 11. Testes de regras de negócio.
ID | 	Requisito relacionado |	Código |	Cenário	Resultado esperado |	Resultado obtido |         	Status          |
| :------ | :------ | :------ | :------ | :------- |:------------------------:|
CT-01 |	RF-03 |	data_inicio / data_fim |	Data final posterior à inicial |	Reserva aceita |     	Reserva aceita      |	Aprovado |
Ct-02 |	RF-03 |	Data_inicio/data_fim |	Data final igual à inicial |	Exibir erro | 	Exibir mensagem de erro |	Aprovado |
CT-03 |	RF-03 |	Data_inicio / data_fim | Data final anterior à inicial |	Exibir erro | 	Exibir mensagem de erro |	Aprovado |
CT-04 |	RF-03 |	Casa_id / casa_ativa |	Se permite reserva em casa desativada |	Exibir erro | 	Exibir mensagem de erro |	Aprovado |
CT-05 |	RF-03 |	Casa_id / casa_ativa |	Se permite reserva sem selecionar casa |	Exibir erro | 	Exibir mensagem de erro |	Aprovado |
CT-06 |	RF-03 |	Casa.permite_noturna |	Se permite reservar uma modalidade noturna pra casa que não permite |	Exibir erro | 	Exibir mensagem de erro |	Aprovado |
						


