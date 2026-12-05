-- Commenti facoltativi della comunità in fondo alle lezioni di «Impara» e ai problemi del Tavolo delle decisioni.
-- Da eseguire una volta nell'SQL Editor di Supabase. Non tocca i dati: amplia solo i temi ammessi
-- con "lezione:<id>" (impara/lezioni.yaml) e "problema:<id>" (tavolo/problemi.yaml).
-- È già compreso in schema.sql: chi riesegue tutto schema.sql non deve eseguire anche questo file.
alter table public.interventi drop constraint if exists interventi_tema_check;
alter table public.interventi add constraint interventi_tema_check
  check (tema ~ '^(generale|metodo|proposta:[0-9]{2}-[PC][0-9]{1,2}|area:[0-9]{2}|scenario:[a-z0-9-]{1,40}|atto:[a-z0-9-]{1,60}|lezione:[a-z0-9-]{1,40}|problema:[a-z0-9-]{1,60})$');
