CREATE TABLE peel_training (
 id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
 length_mm double precision NOT NULL,
 thickness_mm double precision NOT NULL,
 drag double precision NOT NULL,
 torn_ratio double precision NOT NULL,
 usable integer NOT NULL CHECK(usable>=0)
);
CREATE TABLE peel_probes (
 id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
 box_id bigint NOT NULL REFERENCES paper_boxes(id),
 job_id bigint NOT NULL UNIQUE REFERENCES jobs(id),
 at_mm integer NOT NULL CHECK(at_mm>=0),
 drag double precision NOT NULL CHECK(drag BETWEEN 0 AND 1),
 torn_ratio double precision NOT NULL CHECK(torn_ratio BETWEEN 0 AND 1),
 available_mean double precision CHECK(available_mean>=0),
 predict_std double precision CHECK(predict_std>=0),
 conservative integer CHECK(conservative>=0),
 trainer_count integer
);
