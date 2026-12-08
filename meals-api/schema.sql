CREATE TABLE IF NOT EXISTS users (
    id               integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name             text NOT NULL,
    age              integer NOT NULL,
    weight_kg        numeric(5,1) NOT NULL,
    height_cm        integer NOT NULL,
    protein_target_g integer NOT NULL,
    created_at       timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS meals (
    id         integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id    integer NOT NULL REFERENCES users(id),
    eaten_on   date NOT NULL,
    text       text NOT NULL,
    items      jsonb NOT NULL,
    protein_g  numeric(6,1) NOT NULL,
    created_at timestamptz NOT NULL DEFAULT now()
);
