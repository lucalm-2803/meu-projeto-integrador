-- 01-criar-a-tabela.sql — SOLUÇÃO comentada (D4-E2 slides 41 e 42), etapa 1 de 3.
--
--     python rodar-sql.py solucao/lab-03/01-criar-a-tabela.sql
--
-- As três etapas, na ordem que é a aula deste laboratório:
--   1. criar (este arquivo) · 2. vetores/carregar.sql · 3. 02-indexar-e-buscar.sql

-- A extensão vem da imagem pgvector/pgvector:0.8.6-pg16, que já a traz
-- instalada; este comando só a ATIVA neste banco. No perfil leve, o serviço
-- gerenciado também já a traz — o comando é o mesmo.
CREATE EXTENSION IF NOT EXISTS vector;

-- A tabela é a do slide 36, campo por campo. O `caminho` é a ponte com o
-- armazenamento de objetos: o conteúdo mora lá, a tabela guarda o endereço.
-- O vetor declara 384 dimensões porque é a dimensão dos vetores do pacote —
-- errar a dimensão o banco recusa na INSERÇÃO, com mensagem clara (o erro
-- mais comum do laboratório, nota do professor do slide 41).
--
-- ARMADILHA: CREATE TABLE IF NOT EXISTS não conserta tabela que já existe
-- com a forma errada — ele não faz nada e não reclama. Quem já subiu o
-- projeto de referência contra este banco encontra a tabela pronta. O remédio
-- é DROP TABLE documentos; e criar de novo.
CREATE TABLE IF NOT EXISTS documentos (
    id        bigserial PRIMARY KEY,
    caminho   text NOT NULL,          -- a chave no armazenamento
    trecho    text NOT NULL,
    criado_em timestamptz DEFAULT now(),
    vetor     vector(384)              -- dimensão fixa, do seu modelo
);
