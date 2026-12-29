-- Registro de experimentos: qué se probó, cada entrenamiento y sus notas.
BEGIN;

CREATE TABLE experiment (
    id         bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name       text  NOT NULL UNIQUE,
    hypothesis text  NOT NULL,
    changes    jsonb NOT NULL
);

CREATE TABLE run (
    id             bigint  GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    experiment_id  bigint  NOT NULL REFERENCES experiment (id),
    seed           integer NOT NULL CHECK (seed >= 0),
    epochs_run     integer NOT NULL CHECK (epochs_run > 0),
    dataset_sha256 text    NOT NULL CHECK (dataset_sha256 ~ '^[0-9a-f]{64}$'),
    weights_sha256 text    NOT NULL CHECK (weights_sha256 ~ '^[0-9a-f]{64}$'),
    device         text    NOT NULL,
    UNIQUE (experiment_id, seed)
);

CREATE TABLE evaluation (
    run_id        bigint  NOT NULL REFERENCES run (id),
    folder        text    NOT NULL,
    photos_sha256 text    NOT NULL CHECK (photos_sha256 ~ '^[0-9a-f]{64}$'),
    map50         numeric NOT NULL CHECK (map50 BETWEEN 0 AND 1),
    map50_95      numeric NOT NULL CHECK (map50_95 BETWEEN 0 AND 1),
    PRIMARY KEY (run_id, folder)
);

COMMENT ON TABLE experiment IS 'Cada idea que se prueba. Sale de experiments.toml';
COMMENT ON COLUMN experiment.id IS 'Número interno';
COMMENT ON COLUMN experiment.name IS 'Nombre corto y único, en minúsculas';
COMMENT ON COLUMN experiment.hypothesis IS 'Qué se espera que pase, escrito antes de entrenar';
COMMENT ON COLUMN experiment.changes IS 'Opción de train.py que cambia y su valor. Vacío en la referencia';

COMMENT ON TABLE run IS 'Cada entrenamiento de un experimento, uno por semilla';
COMMENT ON COLUMN run.id IS 'Número interno';
COMMENT ON COLUMN run.experiment_id IS 'Experimento al que pertenece';
COMMENT ON COLUMN run.seed IS 'Semilla del entrenamiento, 0 o mayor';
COMMENT ON COLUMN run.epochs_run IS 'Épocas que llegó a hacer';
COMMENT ON COLUMN run.dataset_sha256 IS 'Huella del dataset de entrenamiento, 64 caracteres hexadecimales';
COMMENT ON COLUMN run.weights_sha256 IS 'Huella de best.pt, 64 caracteres hexadecimales';
COMMENT ON COLUMN run.device IS 'Tarjeta gráfica usada, o cpu';

COMMENT ON TABLE evaluation IS 'Notas de un entrenamiento en una carpeta de fotos';
COMMENT ON COLUMN evaluation.run_id IS 'Entrenamiento evaluado';
COMMENT ON COLUMN evaluation.folder IS 'Carpeta dentro de datasets: v1 o hard';
COMMENT ON COLUMN evaluation.photos_sha256 IS 'Huella de esa carpeta, 64 caracteres hexadecimales';
COMMENT ON COLUMN evaluation.map50 IS 'mAP con IoU 0,5. Entre 0 y 1';
COMMENT ON COLUMN evaluation.map50_95 IS 'mAP promedio con IoU de 0,5 a 0,95. Entre 0 y 1';

COMMIT;
