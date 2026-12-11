CREATE TABLE clean_bag_signs (
 id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
 ticket_id bigint NOT NULL UNIQUE REFERENCES resort_tickets(id),
 count_id bigint NOT NULL,
 reviewer_id bigint NOT NULL REFERENCES users(id),
 picked_segments integer NOT NULL CHECK(picked_segments>0),
 FOREIGN KEY(count_id,ticket_id) REFERENCES bag_counts(id,ticket_id)
);
