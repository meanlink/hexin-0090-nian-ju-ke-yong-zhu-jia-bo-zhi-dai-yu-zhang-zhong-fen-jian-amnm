CREATE TABLE resort_tickets (
 id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
 bag_id bigint NOT NULL REFERENCES source_bags(id),
 probe_id bigint NOT NULL REFERENCES peel_probes(id),
 operator_id bigint NOT NULL REFERENCES users(id),
 requested integer NOT NULL CHECK(requested>0),
 state text NOT NULL DEFAULT 'unchecked' CHECK(state IN ('unchecked','recount','ready','signed'))
);
CREATE UNIQUE INDEX one_live_resort ON resort_tickets(bag_id);

CREATE TABLE bag_counts (
 id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
 ticket_id bigint NOT NULL REFERENCES resort_tickets(id),
 mode text NOT NULL CHECK(mode IN ('spot','full')),
 inspector_id bigint NOT NULL REFERENCES users(id),
 seen_serials text[] NOT NULL,
 missing_serials text[] NOT NULL,
 UNIQUE(id,ticket_id)
);
