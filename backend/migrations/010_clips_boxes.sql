CREATE TABLE clip_cabinets (
 id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
 code text NOT NULL UNIQUE,
 strip_pitch_mm integer NOT NULL CHECK(strip_pitch_mm>0)
);
CREATE TABLE paper_boxes (
 id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
 cabinet_id bigint NOT NULL REFERENCES clip_cabinets(id),
 code text NOT NULL UNIQUE,
 total_mm integer NOT NULL CHECK(total_mm>0),
 thickness_mm double precision NOT NULL CHECK(thickness_mm>0)
);
CREATE TABLE source_bags (
 id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
 cabinet_id bigint NOT NULL REFERENCES clip_cabinets(id),
 code text NOT NULL UNIQUE
);
CREATE TABLE original_bag_tabs (
 id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
 bag_id bigint NOT NULL REFERENCES source_bags(id),
 serial text NOT NULL UNIQUE
);
