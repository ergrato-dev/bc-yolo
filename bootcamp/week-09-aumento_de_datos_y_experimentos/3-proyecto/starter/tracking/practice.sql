-- Practica SQL con los resultados de la semana 08. Todo ocurre dentro de una transacción que se deshace.
BEGIN;

INSERT INTO experiment (name, hypothesis, changes) VALUES
    ('nano', 'Alcanza para el dominio', '{}'),
    ('small', 'Gana en fotos difíciles', '{"base": "yolo26s.pt"}');

-- repeat fabrica huellas de mentira: aquí no hay archivos detrás.
INSERT INTO run (experiment_id, seed, epochs_run, dataset_sha256, weights_sha256, device)
SELECT id, seed, 50, repeat('a', 64), repeat('b', 64), 'cpu'
FROM experiment CROSS JOIN (VALUES (0), (1)) AS seeds (seed)
WHERE name IN ('nano', 'small');

INSERT INTO evaluation (run_id, folder, photos_sha256, map50, map50_95)
SELECT run.id, 'hard', repeat('c', 64), 1, notes.map50_95
FROM (VALUES ('nano', 0, 0.976), ('nano', 1, 0.936), ('small', 0, 0.785), ('small', 1, 0.993))
    AS notes (name, seed, map50_95)
JOIN experiment ON experiment.name = notes.name
JOIN run ON run.experiment_id = experiment.id AND run.seed = notes.seed;

\echo '1. Una tabla'
SELECT name, hypothesis FROM experiment ORDER BY name;

\echo '2. Solo algunas filas'
SELECT run_id, map50_95 FROM evaluation WHERE map50_95 < 0.95 ORDER BY map50_95;

\echo '3. Tres tablas unidas'
SELECT experiment.name, run.seed, evaluation.map50_95
FROM evaluation
JOIN run ON run.id = evaluation.run_id
JOIN experiment ON experiment.id = run.experiment_id
ORDER BY experiment.name, run.seed;

\echo '4. Una fila por experimento'
SELECT experiment.name, count(*) AS runs, round(avg(evaluation.map50_95), 3) AS mean,
       min(evaluation.map50_95) AS low, max(evaluation.map50_95) AS high
FROM evaluation
JOIN run ON run.id = evaluation.run_id
JOIN experiment ON experiment.id = run.experiment_id
GROUP BY experiment.name
ORDER BY mean DESC;

ROLLBACK;

\echo '5. Después de deshacer'
SELECT count(*) FROM experiment;
